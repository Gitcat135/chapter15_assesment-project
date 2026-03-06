import os
basedir = os.path.abspath(os.path.dirname(__file__))


class Config(object):
    """Define app configurations"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess'

    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Email configurations
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'prince32cat@gmail.com'
    MAIL_PASSWORD = 'muks nvzf stia bvhb'
    ADMINS = ['prince32cat@gmail.com']
    MAIL_SUPPRESS_SEND = False
    # Pagination

    POSTS_PER_PAGE = int(os.environ.get('POSTS_PER_PAGE', 10))
