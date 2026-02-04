from flask import Flask, render_template, redirect, url_for, session
from config import DevelopmentConfig
from models import db, Usuario
from forms import RegistroForm, LoginForm

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def inicio():
    return render_template('index.html', titulo='Mi App Flask')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    form = RegistroForm()
    if form.validate_on_submit():
        usuario = Usuario(
            username=form.username.data,
            email=form.email.data
        )
        usuario.set_password(form.password.data)
        db.session.add(usuario)
        db.session.commit()
        session['username'] = usuario.username
        return redirect(url_for('inicio'))
    return render_template('registro.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(
            username=form.username.data
        ).first()
        if usuario and usuario.check_password(form.password.data):
            session['username'] = usuario.username
            return redirect(url_for('inicio'))
    return render_template('login.html', form=form)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('inicio'))

@app.route('/perfil')
def perfil():
    if 'username' not in session:
        return redirect(url_for('login'))
    usuario = Usuario.query.filter_by(
        username=session['username']
    ).first()
    return render_template('perfil.html', usuario=usuario)

if __name__ == '__main__':
    app.run(debug=True)