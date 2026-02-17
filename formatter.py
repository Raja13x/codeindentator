import autopep8
import jsbeautifier

def format_python(code):
    try:
        formatted = autopep8.fix_code(code)
        return formatted
    except:
        return code

def format_web(code):
    opts = jsbeautifier.default_options()
    opts.indent_size = 4
    return jsbeautifier.beautify(code, opts)

def format_code(code, lang):

    if lang == "python":
        return format_python(code)

    elif lang in ["javascript","html","css"]:
        return format_web(code)

    elif lang in ["java","c"]:
        return format_web(code)

    else:
        return code