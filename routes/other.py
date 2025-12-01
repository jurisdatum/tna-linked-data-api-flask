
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

# legislature

LEGISLATURE_LABELS = {
    "uri":    _("URI")
}

@other_bp.route('/legislature/<name>/metadata', endpoint='legislature')
def leg(name):
    data = fetch_legislature(name)
    label = data['uri'].rsplit('/', 1)[-1]
    label = re.sub(r'(?<!^)(?=[A-Z])', ' ', label)
    return render_template('pages/other.html',
        class_name='Legislature',
        data=data, label=label, labels=LEGISLATURE_LABELS, links={})


@other_bp.route('/legislature/<name>/metadata/data.<fmt:fmt>')
def leg_data(name, fmt):
    mime = get_mimetype(fmt)
    data = fetch_legislature_raw(name, mime)
    return Response(data, mimetype=mime)

# monarch

MONARCH_LABELS = {
    "uri":    _("URI"),
    "label":  _("Label"),
    "name":   _("Name"),
    "number": _("Number")
}

@other_bp.route('/monarch/<id>/metadata', endpoint='monarch')
def monarch(id):
    data = fetch_monarch(id)
    label = data['label']
    return render_template('pages/other.html',
        class_name='Monarch',
        data=data, label=label, labels=MONARCH_LABELS, links={})


@other_bp.route('/monarch/<id>/metadata/data.<fmt:fmt>')
def monarch_data(id, fmt):
    mime = get_mimetype(fmt)
    data = fetch_monarch_raw(id, mime)
    return Response(data, mimetype=mime)

# reign

REIGN_LABELS = {
    "uri":              _("URI"),
    "label":            _("Label"),
    "monarchs":         _("Monarchs"),
    "startDate":        _("Start Date"),
    "endDate":          _("End Date"),
    "startRegnalYear":  _("Start Regnal Year"),
    "endRegnalYear":    _("End Regnal Year")
}

def make_reign_links(data, reign):
    return {
        'startRegnalYear': url_for('other.regnal_year', reign=reign, year=data['startRegnalYear'], _external=True),
        'endRegnalYear': url_for('other.regnal_year', reign=reign, year=data['endRegnalYear'], _external=True)
    }

@other_bp.route('/reign/<id>/metadata', endpoint='reign')
def reign(id):
    data = fetch_reign(id)
    label = data['label']
    links = make_reign_links(data, id)
    return render_template('pages/other.html',
        class_name='Reign',
        data=data, label=label, labels=REIGN_LABELS, links=links)


@other_bp.route('/reign/<id>/metadata/data.<fmt:fmt>')
def reign_data(id, fmt):
    mime = get_mimetype(fmt)
    data = fetch_reign_raw(id, mime)
    return Response(data, mimetype=mime)

# regnal year

REGNAL_YEAR_LABELS = {
    "uri":              _("URI"),
    "label":        _("Label"),
    "reign":        _("Reign"),
    "yearOfReign":  _("Year of Reign"),
    "startDate":    _("Start Date"),
    "endDate":      _("End Date")
}

def make_regnal_year_links(data):
    return {
        'reign': url_for('other.reign', id=data['reign'], _external=True)
    }

@other_bp.route('/regnal/<reign>/<year>/metadata', endpoint='regnal_year')
def regnal_year(reign, year):
    data = fetch_regnal_year(reign, year)
    label = data['label']
    links = make_regnal_year_links(data)
    return render_template('pages/other.html',
        class_name='RegnalYear',
        data=data, label=label, labels=REGNAL_YEAR_LABELS, links=links)


@other_bp.route('/regnal/<reign>/<year>/metadata/data.<fmt:fmt>')
def regnal_year_data(reign, year, fmt):
    mime = get_mimetype(fmt)
    data = fetch_regnal_year_raw(reign, year, mime)
    return Response(data, mimetype=mime)

# session

SESSION_LABELS = {
    "uri":              _("URI"),
    "label":            _("Label"),
    "description":      _("Description"),
    "legislature":      _("Legislature"),
    "startDate":        _("Start Date"),
    "endDate":          _("End Date"),
    "startRegnalYear":  _("Start Regnal Year"),
    "endRegnalYear":    _("End Regnal Year")
}

def make_session_links(data, reign):
    return {
        'legislature': url_for('other.legislature', name=data['legislature'], _external=True),
        'startRegnalYear': url_for('other.regnal_year', reign=reign, year=data['startRegnalYear'], _external=True),
        'endRegnalYear': url_for('other.regnal_year', reign=reign, year=data['endRegnalYear'], _external=True)
    }

@other_bp.route('/session/<legislature>/<reign>/<session>/metadata', endpoint='session')
@other_bp.route('/session/EnglishParliament/tempincert/metadata', defaults={ 'legislature': 'EnglishParliament', 'reign': None, 'session': 'tempincert' }, endpoint='session-ep')
def session(legislature, reign, session):
    print('legislature', legislature)
    print('reign', reign)
    print('session', session)
    data = fetch_session(legislature, reign, session)
    label = data['label']
    links = make_session_links(data, reign)
    return render_template('pages/other.html',
        class_name='Session',
        data=data, label=label, labels=SESSION_LABELS, links=links)


@other_bp.route('/session/<legislature>/<reign>/<session>/metadata/data.<fmt:fmt>')
@other_bp.route('/session/EnglishParliament/tempincert/metadata/data.<fmt:fmt>', defaults={ 'legislature': 'EnglishParliament', 'reign': None, 'session': 'tempincert' })
def session_data(legislature, reign, session, fmt):
    mime = get_mimetype(fmt)
    data = fetch_session_raw(legislature, reign, session, mime)
    return Response(data, mimetype=mime)
