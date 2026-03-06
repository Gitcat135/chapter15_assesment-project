from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, BooleanField, EmailField, SelectField, TextAreaField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from app.models import User

class EditProfileForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    about_me = TextAreaField('About Me', validators=[Length(min=0, max=140)])
    submit = SubmitField('Edit Profile')

    def __init__(self, original_username, *args, **kwargs) -> None:
        super(EditProfileForm, self).__init__(*args, **kwargs)
        self.original_username = original_username

    def validate_username(self, username):
        if username.data != self.original_username:
            user = User.query.filter_by(username=username.data).first()
            if user is not None:
                raise ValidationError('Please use a different username.')
    



class RegisterForm(FlaskForm):
    """Register Form"""
    username = StringField('Username', validators=[DataRequired(message="Username is required."), Length(min=4 , max=20, message="Username must be between 4 and 20 characters.")])
    password = PasswordField('Password', validators=[DataRequired(message="Password is required."), Length(min=5 , max=20, message="Password must be between 5 and 20 characters.")])
    email = EmailField('Email', validators=[DataRequired(message="Email is required")])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(message="Password is required."),EqualTo('password', message='Passwords must match')])
    submit = SubmitField('Register', render_kw={'style': 'color: green;' 'background-color' 'box-shadow: rgba(0, 0, 0, 0.19) 0px 10px 20px, rgba(0, 0, 0, 0.23) 0px 6px 6px;'})

    def validate_username(self, username):
        """Validate new user username"""
        user= User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Please use a different username.')
    
    def validate_email(self, email):
        """Validate new user email"""
        user=User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Please use a different eamil address.')

class AddproductForm(FlaskForm):
    """Addproduct Form"""
    product_name = StringField('Product Name', validators=[DataRequired(message="Product name is required."),Length(min=2, max=100, message="Product name must be between 2 and 100 characters.")])
    product_decription = PasswordField('Product Decription', validators=[DataRequired(message="Product Decription is required."),Length(min=2, max=100, message="Product description must be between 2 and 100 characters.")])
    stock_available = SelectField('Stock Available', choices=[('1', '1'), ('5', '5'), ('12', '12'), ('20', '20')], validators=[DataRequired(message="You must fill the above.")]) 
    submit = SubmitField('Add Product', render_kw={'style': 'color: green;' 'box-shadow: rgba(0, 0, 0, 0.19) 0px 10px 20px, rgba(0, 0, 0, 0.23) 0px 6px 6px;'})

class LoginForm(FlaskForm):
    """Login Form"""
    username = StringField('Username', validators=[DataRequired(message="Username is required."), Length(min=4 , max=20, message="Username must be between 4 and 20 characters.")])
    password = PasswordField('Password', validators=[DataRequired(message="Password is required."), Length(min=5 , max=20, message="Password must be between 5 and 20 characters.")])
    remember_me = BooleanField('Keep Me Logged In')
    submit = SubmitField('Login', render_kw={'style': 'color: green;' 'box-shadow: rgba(0, 0, 0, 0.19) 0px 10px 20px, rgba(0, 0, 0, 0.23) 0px 6px 6px;'})

class PostForm(FlaskForm):
    """Comment Form"""
    body = TextAreaField('Body', validators=[DataRequired()])
    submit = SubmitField('Post')

class ResetPasswordRequestForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    submit = SubmitField('Request Password Reset')

class ResetPasswordForm(FlaskForm):
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(),EqualTo('password')])
    submit = SubmitField('Reset Password')