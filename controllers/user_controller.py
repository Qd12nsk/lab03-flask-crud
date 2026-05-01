from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user import User

users_bp = Blueprint('users', __name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debe iniciar sesión para acceder', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


@users_bp.route('/')
@login_required
def index():
    users = User.get_all()
    return render_template('users/index.html', users=users)


@users_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        rol = request.form.get('rol', 'usuario')

        errors = []
        if not nombre:
            errors.append('El nombre es obligatorio')
        if not email:
            errors.append('El email es obligatorio')
        if not password:
            errors.append('La contraseña es obligatoria')
        elif len(password) < 6:
            errors.append('La contraseña debe tener al menos 6 caracteres')

        if errors:
            for msg in errors:
                flash(msg, 'danger')
            return render_template('users/create.html', form_data=request.form)

        if User.get_by_email(email):
            flash('El email ya está registrado', 'danger')
            return render_template('users/create.html', form_data=request.form)

        User.create(nombre, email, password, rol)
        flash('Usuario creado exitosamente', 'success')
        return redirect(url_for('users.index'))

    return render_template('users/create.html', form_data={})


@users_bp.route('/editar/<int:user_id>', methods=['GET', 'POST'])
@login_required
def edit(user_id):
    user = User.get_by_id(user_id)
    if not user:
        flash('Usuario no encontrado', 'danger')
        return redirect(url_for('users.index'))

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        rol = request.form.get('rol', 'usuario')

        errors = []
        if not nombre:
            errors.append('El nombre es obligatorio')
        if not email:
            errors.append('El email es obligatorio')
        if password and len(password) < 6:
            errors.append('La contraseña debe tener al menos 6 caracteres')

        if errors:
            for msg in errors:
                flash(msg, 'danger')
            return render_template('users/edit.html', user=user)

        existing = User.get_by_email(email)
        if existing and existing['id'] != user_id:
            flash('El email ya está en uso por otro usuario', 'danger')
            return render_template('users/edit.html', user=user)

        User.update(user_id, nombre, email, rol, password or None)
        flash('Usuario actualizado exitosamente', 'success')
        return redirect(url_for('users.index'))

    return render_template('users/edit.html', user=user)


@users_bp.route('/eliminar/<int:user_id>', methods=['POST'])
@login_required
def delete(user_id):
    if user_id == session.get('user_id'):
        flash('No puede eliminar su propia cuenta', 'danger')
        return redirect(url_for('users.index'))

    user = User.get_by_id(user_id)
    if not user:
        flash('Usuario no encontrado', 'danger')
        return redirect(url_for('users.index'))

    User.delete(user_id)
    flash(f"Usuario '{user['nombre']}' eliminado correctamente", 'success')
    return redirect(url_for('users.index'))
