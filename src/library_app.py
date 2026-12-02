from flask import Flask, request, redirect, url_for, render_template, flash
from pathlib import Path
from datetime import date, timedelta
import sqlite3, os

SCHEMA = '''
CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY, isbn TEXT UNIQUE, title TEXT NOT NULL, author TEXT NOT NULL, category TEXT NOT NULL, total_copies INTEGER NOT NULL CHECK(total_copies>=0), available_copies INTEGER NOT NULL CHECK(available_copies>=0 AND available_copies<=total_copies));
CREATE TABLE IF NOT EXISTS members(id INTEGER PRIMARY KEY, full_name TEXT NOT NULL, email TEXT NOT NULL UNIQUE, joined_on TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS loans(id INTEGER PRIMARY KEY, book_id INTEGER NOT NULL REFERENCES books(id), member_id INTEGER NOT NULL REFERENCES members(id), borrowed_on TEXT NOT NULL, due_on TEXT NOT NULL, returned_on TEXT);
'''
def db(path):
    c=sqlite3.connect(path); c.row_factory=sqlite3.Row; c.execute('PRAGMA foreign_keys=ON'); return c
def create_app(config=None):
    app=Flask(__name__)
    app.config.update(SECRET_KEY=os.getenv('FLASK_SECRET_KEY','dev-key-change-me'), DATABASE=os.getenv('LIBRARY_DATABASE',str(Path(__file__).resolve().parent.parent/'library.db')), LOAN_DAYS=14, MAX_ACTIVE_LOANS=5)
    if config: app.config.update(config)
    Path(app.config['DATABASE']).parent.mkdir(parents=True,exist_ok=True)
    with db(app.config['DATABASE']) as c: c.executescript(SCHEMA)
    def conn(): return db(app.config['DATABASE'])
    @app.get('/')
    def home():
        with conn() as c:
            s=[c.execute('SELECT COUNT(*) FROM books').fetchone()[0],c.execute('SELECT COUNT(*) FROM members').fetchone()[0],c.execute('SELECT COUNT(*) FROM loans WHERE returned_on IS NULL').fetchone()[0],c.execute('SELECT COUNT(*) FROM loans WHERE returned_on IS NULL AND due_on<?',(date.today().isoformat(),)).fetchone()[0]]
        return render_template('home.html',stats=s)
    @app.get('/books')
    def books():
        q=request.args.get('q','').strip()
        with conn() as c: rows=c.execute('SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ? ORDER BY title',(f'%{q}%',)*2+(f'%{q}%',)).fetchall()
        return render_template('books.html',rows=rows,q=q)
    @app.post('/books')
    def add_book():
        try:
            title=request.form.get('title','').strip(); author=request.form.get('author','').strip(); copies=int(request.form.get('copies','1'))
            if not title or not author or copies<0: raise ValueError()
            with conn() as c: c.execute('INSERT INTO books(isbn,title,author,category,total_copies,available_copies) VALUES(?,?,?,?,?,?)',(request.form.get('isbn','').strip() or None,title,author,request.form.get('category','General').strip() or 'General',copies,copies))
            flash('Book added.')
        except ValueError: flash('Enter title, author and a non-negative copy count.')
        except sqlite3.IntegrityError: flash('ISBN already exists.')
        return redirect(url_for('books'))
    @app.get('/members')
    def members():
        with conn() as c: rows=c.execute('SELECT * FROM members ORDER BY full_name').fetchall()
        return render_template('members.html',rows=rows)
    @app.post('/members')
    def add_member():
        name=request.form.get('name','').strip(); email=request.form.get('email','').strip().lower()
        if not name or '@' not in email or '.' not in email.split('@')[-1]: flash('Enter a valid name and email.')
        else:
            try:
                with conn() as c: c.execute('INSERT INTO members(full_name,email,joined_on) VALUES(?,?,?)',(name,email,date.today().isoformat()))
                flash('Member registered.')
            except sqlite3.IntegrityError: flash('Email already registered.')
        return redirect(url_for('members'))
    @app.get('/loans')
    def loans():
        with conn() as c:
            rows=c.execute('SELECT l.*,b.title,m.full_name FROM loans l JOIN books b ON b.id=l.book_id JOIN members m ON m.id=l.member_id ORDER BY l.id DESC').fetchall()
            books=c.execute('SELECT id,title,available_copies FROM books WHERE available_copies>0').fetchall()
            members=c.execute('SELECT id,full_name FROM members').fetchall()
        return render_template('loans.html',rows=rows,books=books,members=members,today=date.today().isoformat())
    @app.post('/checkout')
    def checkout():
        try:
            bid=int(request.form['book']); mid=int(request.form['member'])
            with conn() as c:
                book=c.execute('SELECT * FROM books WHERE id=?',(bid,)).fetchone()
                member=c.execute('SELECT * FROM members WHERE id=?',(mid,)).fetchone()
                count=c.execute('SELECT COUNT(*) FROM loans WHERE member_id=? AND returned_on IS NULL',(mid,)).fetchone()[0]
                if not book or not member: raise ValueError('Unknown book or member.')
                if book['available_copies']<1: raise ValueError('No available copy.')
                if count>=app.config['MAX_ACTIVE_LOANS']: raise ValueError('Active loan limit reached.')
                today=date.today()
                c.execute('INSERT INTO loans(book_id,member_id,borrowed_on,due_on) VALUES(?,?,?,?)',(bid,mid,today.isoformat(),(today+timedelta(days=app.config['LOAN_DAYS'])).isoformat()))
                c.execute('UPDATE books SET available_copies=available_copies-1 WHERE id=?',(bid,))
            flash('Checkout successful.')
        except (ValueError,KeyError) as e: flash(str(e) or 'Invalid checkout.')
        return redirect(url_for('loans'))
    @app.post('/return/<int:lid>')
    def return_book(lid):
        with conn() as c:
            loan=c.execute('SELECT * FROM loans WHERE id=?',(lid,)).fetchone()
            if not loan: flash('Loan not found.')
            elif loan['returned_on']: flash('Loan already returned.')
            else:
                c.execute('UPDATE loans SET returned_on=? WHERE id=?',(date.today().isoformat(),lid))
                c.execute('UPDATE books SET available_copies=available_copies+1 WHERE id=?',(loan['book_id'],))
                flash('Book returned.')
        return redirect(url_for('loans'))
    return app
