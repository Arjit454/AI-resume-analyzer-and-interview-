from flask import Blueprint, render_template
from flask_login import login_required, current_user

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@login_required
def index():
    # this is a placeholder — the real dashboard (scores, charts,
    # recent activity) gets built in the next step
    return render_template("dashboard_placeholder.html", user=current_user)
