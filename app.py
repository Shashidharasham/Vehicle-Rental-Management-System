import os, sqlite3, secrets
from pathlib import Path
from datetime import date
from functools import wraps
from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash, g, abort
from werkzeug.security import generate_password_hash, check_password_hash
ROOT=Path(__file__).parent

def db():
    if 'db' not in g:
        g.db=sqlite3.connect(g.app_db, timeout=15); g.db.row_factory=sqlite3.Row; g.db.execute('PRAGMA foreign_keys=ON')
    return g.db

def guard(admin=False):
    def deco(fn):
        @wraps(fn)
        def wrapped(*a,**kw):
            if not session.get('uid'): return redirect(url_for('auth.login'))
            if admin and session.get('role')!='admin': abort(403)
            return fn(*a,**kw)
        return wrapped
    return deco

auth=Blueprint('auth',__name__); user=Blueprint('user',__name__); booking=Blueprint('booking',__name__); admin=Blueprint('admin',__name__)

def create_app(test_config=None):
    app=Flask(__name__); app.config.update(SECRET_KEY=os.getenv('SECRET_KEY') or secrets.token_hex(32),DATABASE=str(ROOT/'rental.db'),SESSION_COOKIE_HTTPONLY=True,SESSION_COOKIE_SAMESITE='Lax',SESSION_COOKIE_SECURE=os.getenv('HTTPS')=='1')
    if test_config: app.config.update(test_config)
    @app.before_request
    def setup():
        g.app_db=app.config['DATABASE']
        if 'csrf' not in session: session['csrf']=secrets.token_hex(24)
        if request.method=='POST' and not secrets.compare_digest(request.form.get('csrf',''),session['csrf']): abort(400)
    @app.teardown_appcontext
    def close(e):
        if 'db' in g: g.db.close()
    with app.app_context():
        g.app_db=app.config['DATABASE']; c=db(); c.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, full_name TEXT NOT NULL,email TEXT UNIQUE COLLATE NOCASE NOT NULL,password_hash TEXT NOT NULL,role TEXT DEFAULT 'user',phone TEXT DEFAULT '',license_number TEXT DEFAULT '');
        CREATE TABLE IF NOT EXISTS vehicles(id INTEGER PRIMARY KEY,name TEXT,brand TEXT,model_year INTEGER,category TEXT,transmission TEXT,fuel_type TEXT,seats INTEGER,daily_rate REAL CHECK(daily_rate>0),location TEXT,license_plate TEXT UNIQUE,is_available INTEGER DEFAULT 1);
        CREATE TABLE IF NOT EXISTS bookings(id INTEGER PRIMARY KEY,user_id INTEGER REFERENCES users(id),vehicle_id INTEGER REFERENCES vehicles(id),start_date TEXT,end_date TEXT,days INTEGER,daily_rate REAL,total_price REAL,pickup_location TEXT,notes TEXT,status TEXT DEFAULT 'pending');
        CREATE TABLE IF NOT EXISTS seeded(id INTEGER PRIMARY KEY);''')
        if not c.execute('SELECT 1 FROM seeded').fetchone():
            c.executemany('INSERT INTO vehicles(name,brand,model_year,category,transmission,fuel_type,seats,daily_rate,location,license_plate) VALUES(?,?,?,?,?,?,?,?,?,?)', [('Swift','Maruti Suzuki',2024,'Hatchback','Manual','Petrol',5,1499,'Coimbatore','TN-DEMO-01'),('Thar','Mahindra',2024,'SUV','Manual','Diesel',4,3499,'Jaipur','RJ-DEMO-02'),('Nexon EV','Tata',2025,'Electric','Automatic','Electric',5,2499,'Bengaluru','KA-DEMO-03'),('Innova Hycross','Toyota',2024,'MPV','Automatic','Hybrid',7,4299,'Chennai','TN-DEMO-04'),('City','Honda',2024,'Sedan','Automatic','Petrol',5,2299,'Mumbai','MH-DEMO-05'),('Scorpio N','Mahindra',2025,'SUV','Manual','Diesel',7,3799,'Delhi','DL-DEMO-06')]); c.execute('INSERT INTO seeded VALUES(1)'); c.commit()
    for bp in (auth,user,booking,admin): app.register_blueprint(bp,url_prefix='/'+bp.name)
    @app.route('/')
    def home(): return render_template('home.html',vehicles=db().execute('SELECT * FROM vehicles WHERE is_available=1 LIMIT 3').fetchall())
    @app.errorhandler(400)
    @app.errorhandler(403)
    @app.errorhandler(404)
    @app.errorhandler(500)
    def error(e): return render_template('error.html',error=e),e.code
    @app.cli.command('create-admin')
    def create_admin():
        import getpass
        g.app_db=app.config['DATABASE']; email=input('Email: ').strip().lower(); name=input('Name: ').strip(); pw=getpass.getpass('Password: ')
        if len(pw)<8 or not email or not name: raise ValueError('Enter valid details and 8+ character password')
        db().execute('INSERT INTO users(full_name,email,password_hash,role) VALUES(?,?,?,?)',(name,email,generate_password_hash(pw),'admin')); db().commit(); print('Admin created')
    return app

@auth.route('/<mode>',methods=['GET','POST'])
def account(mode):
    if mode not in ('login','register'): abort(404)
    if request.method=='POST':
        email=request.form.get('email','').strip().lower(); pw=request.form.get('password',''); name=request.form.get('full_name','').strip()
        if mode=='register':
            if not name or '@' not in email or len(pw)<8: flash('Enter a name, valid email and password of 8+ characters.')
            else:
                try:
                    db().execute('INSERT INTO users(full_name,email,password_hash) VALUES(?,?,?)',(name,email,generate_password_hash(pw))); db().commit(); flash('Account created. Sign in.'); return redirect(url_for('auth.login'))
                except sqlite3.IntegrityError: flash('Email already registered.')
        else:
            u=db().execute('SELECT * FROM users WHERE email=?',(email,)).fetchone()
            if u and check_password_hash(u['password_hash'],pw):
                session.clear(); session.update(uid=u['id'],role=u['role'],name=u['full_name']); return redirect(url_for('admin.dashboard' if u['role']=='admin' else 'user.dashboard'))
            flash('Invalid email or password.')
    return render_template('account.html',mode=mode)
auth.add_url_rule('/login',endpoint='login',view_func=lambda: account('login'),methods=['GET','POST'])
@auth.post('/logout')
def logout(): session.clear(); return redirect('/')

@user.get('/dashboard')
@guard()
def dashboard(): return render_template('dashboard.html',rows=customer_rows(),admin=False)
@user.get('/vehicles')
def vehicles():
    q=request.args.get('q',''); cat=request.args.get('category',''); city=request.args.get('city',''); rows=db().execute('SELECT * FROM vehicles WHERE is_available=1 AND (name||brand) LIKE ? AND category LIKE ? AND location LIKE ?',('%'+q+'%','%'+cat+'%','%'+city+'%')).fetchall(); return render_template('vehicles.html',vehicles=rows)
@user.route('/profile',methods=['GET','POST'])
@guard()
def profile():
    if request.method=='POST':
        name=request.form.get('full_name','').strip()
        if name: db().execute('UPDATE users SET full_name=?,phone=?,license_number=? WHERE id=?',(name,request.form.get('phone',''),request.form.get('license_number',''),session['uid'])); db().commit(); session['name']=name; flash('Profile updated.')
    return render_template('profile.html',u=db().execute('SELECT * FROM users WHERE id=?',(session['uid'],)).fetchone())
def customer_rows(): return db().execute('SELECT b.*,v.name,u.full_name FROM bookings b JOIN vehicles v ON v.id=b.vehicle_id JOIN users u ON u.id=b.user_id WHERE b.user_id=? ORDER BY b.id DESC',(session['uid'],)).fetchall()
@booking.get('/my')
@guard()
def my(): return render_template('bookings.html',rows=customer_rows(),admin=False)
@booking.route('/create',methods=['GET','POST'])
@guard()
def create():
    v=db().execute('SELECT * FROM vehicles WHERE id=?',(request.values.get('vehicle_id'),)).fetchone()
    if not v or not v['is_available']: abort(404)
    if request.method=='POST':
        try:
            start=date.fromisoformat(request.form['start']); end=date.fromisoformat(request.form['end']); days=(end-start).days
            if start<date.today() or days<1 or days>90: raise ValueError('Choose a future pickup and return 1–90 days later.')
            c=db(); c.execute('BEGIN IMMEDIATE'); fresh=c.execute('SELECT * FROM vehicles WHERE id=?',(v['id'],)).fetchone()
            if not fresh or not fresh['is_available'] or c.execute("SELECT 1 FROM bookings WHERE vehicle_id=? AND status IN ('pending','confirmed') AND start_date<? AND end_date>?",(v['id'],str(end),str(start))).fetchone(): raise ValueError('Vehicle unavailable for those dates.')
            c.execute('INSERT INTO bookings(user_id,vehicle_id,start_date,end_date,days,daily_rate,total_price,pickup_location,notes) VALUES(?,?,?,?,?,?,?,?,?)',(session['uid'],v['id'],str(start),str(end),days,fresh['daily_rate'],round(days*fresh['daily_rate'],2),fresh['location'],request.form.get('notes',''))); c.commit(); flash('Reservation submitted for approval.'); return redirect(url_for('booking.my'))
        except (ValueError,KeyError) as e: db().rollback(); flash(str(e))
    return render_template('reserve.html',v=v,today=date.today().isoformat())
@booking.post('/<int:id>/cancel')
@guard()
def cancel(id):
    c=db(); c.execute("UPDATE bookings SET status='cancelled' WHERE id=? AND user_id=? AND status IN ('pending','confirmed')",(id,session['uid'])); c.commit(); return redirect(url_for('booking.my'))
@admin.get('/dashboard')
@guard(True)
def dashboard():
    c=db(); stats=[('Fleet',c.execute('SELECT count(*) FROM vehicles').fetchone()[0]),('Pending',c.execute("SELECT count(*) FROM bookings WHERE status='pending'").fetchone()[0]),('Customers',c.execute("SELECT count(*) FROM users WHERE role='user'").fetchone()[0]),('Completed revenue','₹{:,.0f}'.format(c.execute("SELECT coalesce(sum(total_price),0) FROM bookings WHERE status='completed'").fetchone()[0]))]; return render_template('dashboard.html',admin=True,stats=stats,rows=[])
@admin.get('/bookings')
@guard(True)
def bookings(): return render_template('bookings.html',admin=True,rows=db().execute('SELECT b.*,v.name,u.full_name FROM bookings b JOIN vehicles v ON v.id=b.vehicle_id JOIN users u ON u.id=b.user_id ORDER BY b.id DESC').fetchall())
@admin.post('/bookings/<int:id>/status')
@guard(True)
def status(id):
    target=request.form.get('status'); allowed={'confirmed':('pending',),'completed':('confirmed',),'cancelled':('pending','confirmed')}; c=db(); b=c.execute('SELECT status FROM bookings WHERE id=?',(id,)).fetchone()
    if b and b['status'] in allowed.get(target,()): c.execute('UPDATE bookings SET status=? WHERE id=?',(target,id)); c.commit()
    return redirect(url_for('admin.bookings'))
@admin.route('/vehicles',methods=['GET','POST'])
@guard(True)
def fleet():
    c=db()
    if request.method=='POST':
        try:
            fields=['name','brand','model_year','category','transmission','fuel_type','seats','daily_rate','location','license_plate']; vals=[request.form[k].strip() for k in fields]; assert all(vals) and float(vals[7])>0 and int(vals[6])>0 and 1900<=int(vals[2])<=2100
            if request.form.get('id'): c.execute('UPDATE vehicles SET '+','.join(k+'=?' for k in fields)+' WHERE id=?',(*vals,request.form['id']))
            else: c.execute('INSERT INTO vehicles('+','.join(fields)+') VALUES('+','.join('?' for _ in fields)+')',vals)
            c.commit(); flash('Fleet saved.')
        except (ValueError,AssertionError,KeyError,sqlite3.IntegrityError): c.rollback(); flash('Invalid or duplicate vehicle details.')
        return redirect(url_for('admin.fleet'))
    return render_template('fleet.html',vehicles=c.execute('SELECT * FROM vehicles').fetchall(),edit=c.execute('SELECT * FROM vehicles WHERE id=?',(request.args.get('edit'),)).fetchone())
@admin.post('/vehicles/<int:id>/<action>')
@guard(True)
def change(id,action):
    c=db()
    if action=='toggle': c.execute('UPDATE vehicles SET is_available=1-is_available WHERE id=?',(id,))
    elif action=='delete':
        try: c.execute('DELETE FROM vehicles WHERE id=?',(id,))
        except sqlite3.IntegrityError: flash('Vehicle has booking history; disable instead.')
    c.commit(); return redirect(url_for('admin.fleet'))
@admin.get('/users')
@guard(True)
def users(): return render_template('users.html',rows=db().execute('SELECT id,full_name,email,role FROM users').fetchall())
if __name__=='__main__': create_app().run(debug=False)
