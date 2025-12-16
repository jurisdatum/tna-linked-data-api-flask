
from flask import Blueprint, Response, render_template
from flask_babel import gettext as _

from api.definition import fetch_class, fetch_class_format
from routes.interpretation import get_mimetype
from routes.other import complete_fields

definition_bp = Blueprint('definition', __name__)

DEF_FIELDS = [
    { 'key': 'uri' },
    { 'key': 'type', 'iri': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#type', 'link': True },
    { 'key': 'label', 'iri': 'http://www.w3.org/2000/01/rdf-schema#label' },
    { 'key': 'comment', 'iri': 'http://www.w3.org/2000/01/rdf-schema#comment' },
    { 'key': 'subClassOf', 'label': _("Subclass of"), 'iri': 'https://www.w3.org/2000/01/rdf-schema#subClassOf', 'link': True },
    { 'key': 'subPropertyOf', 'label': _("Subproperty of"), 'iri': 'http://www.w3.org/2000/01/rdf-schema#subPropertyOf', 'link': True },
    { 'key': 'disjointWith', 'label': _("Disjoint with"), 'iri': 'http://www.w3.org/2002/07/owl#disjointWith', 'link': True },
    { 'key': 'domain', 'iri': 'http://www.w3.org/2000/01/rdf-schema#domain', 'link': True },
    { 'key': 'range', 'iri': 'http://www.w3.org/2000/01/rdf-schema#range', 'link': True }
]
complete_fields(DEF_FIELDS)

@definition_bp.route('/def/legislation/<name>', endpoint='definition')
def definition(name):
    data = fetch_class(name)
    return render_template('pages/other.html',
        fields=DEF_FIELDS, data=data)


@definition_bp.route('/def/legislation/<name>/data.<fmt:fmt>')
def definition_data(name, fmt):
    mime = get_mimetype(fmt)
    data = fetch_class_format(name, mime)
    return Response(data, mimetype=mime)
