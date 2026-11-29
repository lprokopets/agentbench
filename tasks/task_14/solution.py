import re


def _valid_pattern(p):
    i = 0
    n = len(p)
    while i < n:
        c = p[i]
        if c == "[":
            j = i + 1
            if j < n and p[j] in "!^":
                j += 1
            if j < n and p[j] == "]":
                j += 1
            while j < n and p[j] != "]":
                j += 1
            if j >= n:
                return False  # unclosed class
            i = j + 1
        elif c == "*":
            # count consecutive stars
            j = i
            while j < n and p[j] == "*":
                j += 1
            stars = j - i
            if stars >= 2:
                # ** must be whole segment
                left_ok = i == 0 or p[i - 1] == "/"
                right_ok = j == n or p[j] == "/"
                if not (left_ok and right_ok):
                    return False
            i = j
        else:
            i += 1
    return True


def _parse_class(p, i):
    # p[i] == '[' ; returns (regex_fragment, next_index) or None
    j = i + 1
    neg = False
    if j < len(p) and p[j] in "!^":
        neg = True
        j += 1
    if j < len(p) and p[j] == "]":
        # literal ']' first char
        j += 1
    while j < len(p) and p[j] != "]":
        j += 1
    if j >= len(p):
        return None
    body = p[i + 1:j]
    # escape only regex-special chars that break classes; keep '-' so ranges work
    body = body.replace("\\", "\\\\").replace("]", "\\]").replace("^", "\\^")
    if neg:
        frag = "[^" + body + "]"
    else:
        if body and body[0] == "^":
            body = "\\" + body
        frag = "[" + body + "]"
    return frag, j + 1


def glob_match(pattern, path):
    try:
        if not isinstance(pattern, str) or not isinstance(path, str):
            return False
        pattern = pattern.strip("/")
        path = path.strip("/")
        if not pattern or not path:
            return False
        if not _valid_pattern(pattern):
            return False
        # convert to regex over the full string with '/' explicit
        regex = ""
        i = 0
        n = len(pattern)
        while i < n:
            c = pattern[i]
            if c == "[":
                r = _parse_class(pattern, i)
                if r is None:
                    return False
                frag, i = r
                regex += frag
            elif c == "*":
                j = i
                while j < n and pattern[j] == "*":
                    j += 1
                if j - i >= 2:
                    # ** spans slashes; absorb the preceding '/' (already
                    # emitted) so "a/**/b" matches "a/b" and "src/**" matches "src"
                    prev_slash = i > 0 and pattern[i - 1] == "/"
                    if prev_slash:
                        # remove the trailing escaped '/' from regex, fold into group
                        assert regex.endswith("/")
                        regex = regex[:-1]
                        if j >= n:
                            regex += "(?:/.*)?"
                        else:
                            regex += "(?:/.*)?/"
                            if pattern[j] == "/":
                                j += 1
                    elif i == 0 and j < n and pattern[j] == "/":
                        # leading **/ — may match empty (a.py matches **/*.py)
                        regex += "(?:.*/)?"
                        j += 1  # consume the following '/'
                    else:
                        regex += ".*"
                else:
                    regex += "[^/]*"
                i = j
            elif c == "?":
                regex += "[^/]"
                i += 1
            else:
                regex += re.escape(c)
                i += 1
        return re.fullmatch(regex, path) is not None
    except Exception:
        return False
