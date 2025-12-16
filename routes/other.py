
import re

from flask import Blueprint, Response, render_template, url_for
from flask_babel import gettext as _

from api.legislature import fetch as fetch_legislature, fetch_raw as fetch_legislature_raw
from api.monarch import fetch as fetch_monarch, fetch_raw as fetch_monarch_raw
from api.reign import fetch as fetch_reign, fetch_raw as fetch_reign_raw
from api.regnal_year import fetch as fetch_regnal_year, fetch_raw as fetch_regnal_year_raw
from api.session import fetch as fetch_session, fetch_raw as fetch_session_raw
from routes.interpretation import get_mimetype

other_bp = Blueprint('other', __name__)

def complete_fields(fields):
    for field in fields:
        if field['key'] == 'uri':
            field['label'] = _('URI')
        elif 'label' not in field:
            label = field['key']
            label = label[:1].upper() + label[1:]
            label = re.sub(r'(?<!^)(?=[A-Z])', ' ', label)
            field['label'] = _(label)
        if field['key'] == 'uri':
            continue
        if field['key'] == 'type':
            continue
        if field['key'] == 'label':
            continue
        if field['key'] == 'comment':
            continue
        if 'iri' not in field:
            field['iri'] = 'http://www.legislation.gov.uk/def/legislation/' + field['key']

# legislature

LEGISLATURE_FIELDS = [
    { 'key': 'uri' },
    { 'key': 'type', 'link': True }
]
complete_fields(LEGISLATURE_FIELDS)

@other_bp.route('/legislature/<name>/metadata', endpoint='legislature')
def leg(name):
    data = fetch_legislature(name)
    label = data['uri'].rsplit('/', 1)[-1]
    label = re.sub(r'(?<!^)(?=[A-Z])', ' ', label)
    return render_template('pages/other.html',
        label=label, fields=LEGISLATURE_FIELDS, data=data)


@other_bp.route('/legislature/<name>/metadata/data.<fmt:fmt>')
def leg_data(name, fmt):
    mime = get_mimetype(fmt)
    data = fetch_legislature_raw(name, mime)
    return Response(data, mimetype=mime)

# monarch

MONARCH_FIELDS = [
    { 'key': 'uri' },
    { 'key': 'type', 'link': True },
    { 'key': 'label' },
    { 'key': 'regnalName' },
    { 'key': 'regnalNumber' }
]
complete_fields(MONARCH_FIELDS)


@other_bp.route('/monarch/<id>/metadata', endpoint='monarch')
def monarch(id):
    data = fetch_monarch(id)
    return render_template('pages/other.html',
        fields=MONARCH_FIELDS, data=data)


@other_bp.route('/monarch/<id>/metadata/data.<fmt:fmt>')
def monarch_data(id, fmt):
    mime = get_mimetype(fmt)
    data = fetch_monarch_raw(id, mime)
    return Response(data, mimetype=mime)

# reign

REIGN_FIELDS = [
    { 'key': 'uri' },
    { 'key': 'type', 'link': True },
    { 'key': 'label' },
    { 'key': 'monarch', 'link': True },
    { 'key': 'startDate' },
    { 'key': 'endDate' },
    { 'key': 'startCalendarYear' },
    { 'key': 'endCalendarYear' },
    { 'key': 'startRegnalYear', 'link': True },
    { 'key': 'endRegnalYear', 'link': True },
    { 'key': 'overlapsCalendarYear', 'ignore': True },
    { 'key': 'overlapsRegnalYear', 'ignore': True }
]
complete_fields(REIGN_FIELDS)


@other_bp.route('/reign/<id>/metadata', endpoint='reign')
def reign(id):
    data = fetch_reign(id)
    return render_template('pages/other.html',
        fields=REIGN_FIELDS, data=data)


@other_bp.route('/reign/<id>/metadata/data.<fmt:fmt>')
def reign_data(id, fmt):
    mime = get_mimetype(fmt)
    data = fetch_reign_raw(id, mime)
    return Response(data, mimetype=mime)

# regnal year

REGNAL_YEAR_LABELS = {
    "uri":                  _("URI"),
    "type":                 _("Type"),
    "label":                _("Label"),
    "reign":                _("Reign"),
    "yearOfReign":          _("Year of Reign"),
    "startDate":            _("Start Date"),
    "endDate":              _("End Date"),
    "startCalendarYear":    _("Start Calendar Year"),
    "endCalendarYear":      _("End Calendar Year"),
    "overlapsCalendarYear": _("Overlaps Calendar Year")
}
REGNAL_YEAR_FIELDS = [
    { 'key': 'uri' },
    { 'key': 'type', 'link': True },
    { 'key': 'label' },
    { 'key': 'reign', 'link': True },
    { 'key': 'yearOfReign' },
    { 'key': 'startDate' },
    { 'key': 'endDate' },
    { 'key': 'startCalendarYear' },
    { 'key': 'endCalendarYear' },
    { 'key': 'overlapsCalendarYear', 'ignore': True }
]
complete_fields(REGNAL_YEAR_FIELDS)

@other_bp.route('/regnal/<reign>/<year>/metadata', endpoint='regnal_year')
def regnal_year(reign, year):
    data = fetch_regnal_year(reign, year)
    return render_template('pages/other.html',
        fields=REGNAL_YEAR_FIELDS, data=data)


@other_bp.route('/regnal/<reign>/<year>/metadata/data.<fmt:fmt>')
def regnal_year_data(reign, year, fmt):
    mime = get_mimetype(fmt)
    data = fetch_regnal_year_raw(reign, year, mime)
    return Response(data, mimetype=mime)

# session

SESSION_FIELDS = [
    { 'key': 'uri' },
    { 'key': 'type', 'link': True },
    { 'key': 'label' },
    { 'key': 'comment' },
    { 'key': 'sessionOf', 'link': True },
    { 'key': 'startDate' },
    { 'key': 'endDate' },
    { 'key': 'startRegnalYear', 'link': True },
    { 'key': 'endRegnalYear', 'link': True }
]
complete_fields(SESSION_FIELDS)

@other_bp.route('/session/<legislature>/<reign>/<session>/metadata', endpoint='session')
@other_bp.route('/session/EnglishParliament/tempincert/metadata', defaults={ 'legislature': 'EnglishParliament', 'reign': None, 'session': 'tempincert' }, endpoint='session-ep')
def session(legislature, reign, session):
    data = fetch_session(legislature, reign, session)
    return render_template('pages/other.html',
        fields=SESSION_FIELDS, data=data)


@other_bp.route('/session/<legislature>/<reign>/<session>/metadata/data.<fmt:fmt>')
@other_bp.route('/session/EnglishParliament/tempincert/metadata/data.<fmt:fmt>', defaults={ 'legislature': 'EnglishParliament', 'reign': None, 'session': 'tempincert' })
def session_data(legislature, reign, session, fmt):
    mime = get_mimetype(fmt)
    data = fetch_session_raw(legislature, reign, session, mime)
    return Response(data, mimetype=mime)
