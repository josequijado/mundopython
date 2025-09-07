# En blog/templatetags/form_filters.py

from django import template

register = template.Library()

@register.filter(name='add_attr')
def add_attr(field, css):
    """
    Filtro para añadir múltiples atributos a un campo de formulario.
    Uso: {{ form.campo|add_attr:"placeholder:Texto,autocomplete:off" }}
    """
    attrs = {}
    # Dividimos la cadena por comas para obtener cada par 'clave:valor'
    definitions = css.split(',')

    for d in definitions:
        if ':' in d:
            key, val = d.split(':', 1)
            attrs[key.strip()] = val.strip()

    return field.as_widget(attrs=attrs)
