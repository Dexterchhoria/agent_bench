def classify_error(stderr):

    error = stderr.lower()


    if "syntaxerror" in error:

        return "syntax"


    if "modulenotfounderror" in error:

        return "missing_dependency"


    if "importerror" in error:

        return "import"


    if "assert" in error:

        return "test_failure"


    if "typeerror" in error:

        return "type"


    if "attributeerror" in error:

        return "attribute"


    if "indentationerror" in error:

        return "indentation"


    return "unknown"