
from urllib.parse import urlencode

from flask import Blueprint, Response, render_template, request, url_for
from flask_babel import lazy_gettext as _

from api.items import fetch_items, fetch_items_format
from routes.interpretation import get_mimetype

items_bp = Blueprint('items', __name__)

@items_bp.route('/<type>/metadata', defaults={'year': None})
@items_bp.route('/<type>/<int:year>/metadata')
def items(type, year):
    sort = request.args.get('sort')
    page = request.args.get('page', type=int)
    data = fetch_items(type, year, sort, page)
    title = make_page_title(type, year)
    def _make_url(sort, page = None):
        return url_for('items.items', type=type, year=year, sort=sort, page=page, _external=True)
    links = {
        'prev': _make_url(sort, data['meta']['page'] - 1) if data['meta']['page'] > 1 else None,
        'next': _make_url(sort, data['meta']['page'] + 1) if len(data['items']) == data['meta']['pageSize'] else None,
        'sort': {
            '-year': _make_url('-year'),
            'year': _make_url('year'),
            'title': _make_url('title'),
            '-title': _make_url('-title'),
            'citation': _make_url('citation'),
            '-citation': _make_url('-citation'),
            'number': _make_url('number'),
            '-number': _make_url('-number')
        }
    }
    query_string = {'sort': sort, 'page': page}
    query_string = {k: v for k, v in query_string.items() if v is not None}
    query_string = '?' + urlencode(query_string) if query_string else None
    return render_template('pages/items.html', page=data, title=title, links=links, sort=sort, query_string=query_string)


@items_bp.route('/<type>/metadata/data.<fmt:fmt>', defaults={'year': None})
@items_bp.route('/<type>/<int:year>/metadata/data.<fmt:fmt>')
def items_data(type, year, fmt):
    sort = request.args.get('sort')
    page = request.args.get('page', type=int)
    mime = get_mimetype(fmt)
    data = fetch_items_format(type, year, sort, page, mime)
    return Response(data, mimetype=mime)

# labels

plural_type_labels = {
    'ukpga': _('UK Public General Acts'),
    'ukla': _('UK Local Acts'),
    'ukppa': _('UK Private and Personal Acts'),
    'asp': _('Acts of the Scottish Parliament'),
    'nia': _('Acts of the Northern Ireland Assembly'),
    'aosp': _('Acts of the Old Scottish Parliament'),
    'aep': _('Acts of the English Parliament'),
    'aip': _('Acts of the Old Irish Parliament'),
    'apgb': _('Acts of the Parliament of Great Britain'),
    'gbla': _('Local Acts of the Parliament of Great Britain'),
    'gbppa': _('???'),  # ToDo
    'anaw': _('Acts of the National Assembly for Wales'),
    'asc': _('Acts of Senedd Cymru'),
    'mwa': _('Measures of the National Assembly for Wales'),
    'ukcm': _('Church Measures'),
    'mnia': _('Measures of the Northern Ireland Assembly'),
    'apni': _('Acts of the Northern Ireland Parliament'),
    'uksi': _('UK Statutory Instruments'),
    'ukmd': _('UK Ministerial Directions'),
    'ukmo': _('UK Ministerial Orders'),
    'uksro': _('UK Statutory Rules and Orders'),
    'wsi': _('Wales Statutory Instruments'),
    'ssi': _('Scottish Statutory Instruments'),
    'nisi': _('Northern Ireland Orders in Council'),
    'nisr': _('Northern Ireland Statutory Rules'),
    'ukci': _('Church Instruments'),
    'nisro': _('Northern Ireland Statutory Rules and Orders'),

    'ukdsi': _('UK Draft Statutory Instruments'),
    'sdsi': _('Scottish Draft Statutory Instruments'),
    'nidsr': _('Northern Ireland Draft Statutory Rules'),

    'eur': _('Regulations originating from the EU'),
    'eudn': _('Decisions originating from the EU'),
    'eudr': _('Directives originating from the EU'),
}

def make_page_title(type, year):
    if not year:
        return plural_type_labels.get(type, type)
    return plural_type_labels.get(type, type) + ' ' + _('from') + ' ' + str(year)
