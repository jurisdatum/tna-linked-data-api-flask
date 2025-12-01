
from flask import Blueprint, Response, render_template
from flask_babel import gettext as _

from api.clazz import fetch_class, fetch_class_format
from routes.interpretation import get_mimetype

class_bp = Blueprint('class', __name__)

LABELS = {
    "uri":    _("URI"),
    "subClassOf":  _("Subclass of"),
    "label":  _("Label"),
    "comment":   _("Comment"),
    "disjointWith": _("Disjoint with"),
    "acronym": _("Acronym")
}

@class_bp.route('/def/legislation/<name>', endpoint='class')
def clazz(name):
    data = fetch_class(name)
    return render_template('pages/clazz.html', clazz=data, labels=LABELS)


@class_bp.route('/def/legislation/<name>/data.<fmt:fmt>')
def clazz_data(name, fmt):
    mime = get_mimetype(fmt)
    data = fetch_class_format(name, mime)
    return Response(data, mimetype=mime)
