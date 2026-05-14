def detect_regressions(
    previous_results,
    current_results
):

    regressions = []


    for test_name, previous_passed in previous_results.items():

        current_passed = current_results.get(
            test_name,
            False
        )


        if previous_passed and not current_passed:

            regressions.append(test_name)


    return regressions