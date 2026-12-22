from app import flask_app, log
from app.presentation.layout.utils import flash_plus
from app.private_access import get_client_ip, is_access_allowed
from flask import redirect, request, url_for
from flask_login import current_user, logout_user


# Only users with the remote-flag set have access from a public ip address.
# When not logged in, only the login pages (and the javascript they need) are available, i.e. not the badge page.
# The api has its own check, see key_required
@flask_app.before_request
def check_remote_access():
    if request.endpoint in ('static', 'serve_js') or request.blueprint == 'api' or is_access_allowed():
        return
    if current_user.is_authenticated:
        log.error(f'Remote access not allowed for user {current_user.username}, from {get_client_ip()}')
        logout_user()
    elif request.blueprint == 'auth':
        return
    flash_plus('Je hebt geen toegang van buiten het lokale netwerk')
    return redirect(url_for('auth.login'))


#called each time a request is received from the client.
# @flask_app.context_processor
# def inject_academic_year():
#     test_server = mutils.return_common_info()
#     return dict(test_server=test_server)
#
