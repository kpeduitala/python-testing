*** Settings ***
Documentation       Tuoterekisterin hyväksymistestit Chromium-selaimella.
Library             Browser
Library             String
Suite Setup         New Browser    chromium    headless=${HEADLESS}
Suite Teardown      Close Browser
Test Setup          Avaa uusi selainistunto
Test Teardown       Close Context

*** Variables ***
${PERUSOSOITE}       http://127.0.0.1:5000
${HEADLESS}          ${TRUE}
${SALASANA}          VainHarjoitukseen123!

*** Test Cases ***
Etusivu näyttää tuotelistan
    [Tags]    perus
    Go To    ${PERUSOSOITE}/
    Get Text    h2    ==    Tuotteet
    Get Element States    table    *=    visible

Uudella tunnuksella voi kirjautua sisään
    [Tags]    rekisterointi
    ${tunnus}=    Luo harjoitustunnus
    Rekisteröidy    ${tunnus}    ${SALASANA}
    Get Text    h2    ==    Kirjaudu
    Täytä ja lähetä lomake    ${tunnus}    ${SALASANA}
    Get Text    h2    ==    Tuotteet
    Get Element States    a[href="/logout"]    *=    visible

Käytössä olevan tunnuksen rekisteröinti estetään
    [Tags]    rekisterointi
    ${tunnus}=    Luo harjoitustunnus
    Rekisteröidy    ${tunnus}    ${SALASANA}
    Get Text    h2    ==    Kirjaudu
    Rekisteröidy    ${tunnus}    EriHarjoitussalasana123!
    Get Text    h2    ==    Rekisteröidy
    Get Text    [role="alert"]    ==    Käyttäjätunnus on jo käytössä.

*** Keywords ***
Avaa uusi selainistunto
    New Context
    New Page

Luo harjoitustunnus
    ${osa}=    Generate Random String    12    [LOWER][NUMBERS]
    RETURN    robot_${osa}

Rekisteröidy
    [Arguments]    ${tunnus}    ${salasana}
    Go To    ${PERUSOSOITE}/signup
    Täytä ja lähetä lomake    ${tunnus}    ${salasana}

Täytä ja lähetä lomake
    [Arguments]    ${tunnus}    ${salasana}
    Fill Text    input[name="username"]    ${tunnus}
    Fill Secret    input[name="password"]    $salasana
    Click    button[type="submit"]
