*** Settings ***
Library           Process
Library           RequestsLibrary
Suite Setup       Start Web Application
Suite Teardown    Stop Web Application
Test Setup        Create Web Session
Test Teardown     Delete All Sessions

*** Variables ***
${PROJECT_ROOT}    ${CURDIR}${/}../..
${PORT}            18991
${BASE_URL}        http://127.0.0.1:${PORT}

*** Test Cases ***
Front Page Lists All Game Modes
    ${response}=    GET On Session    kps    /
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Pelaaja vastaan pelaaja
    Should Contain    ${response.text}    Pelaaja vastaan tekoäly
    Should Contain    ${response.text}    Pelaaja vastaan parannettu tekoäly
    Should Contain    ${response.text}    ekan_nimi
    Should Contain    ${response.text}    tokan_nimi
    Should Contain    ${response.text}    Tekoälylle arvotaan nimi automaattisesti.

AI Game Records The Round
    Start Game    b
    Submit Move    k
    ${response}=    GET On Session    kps    /
    Should Contain    ${response.text}    Pelitilanne: 0 - 1
    Should Contain    ${response.text}    Testaaja: Kivi
    Should Contain    ${response.text}    Paperi

Improved AI Game Records The Round
    Start Game    c
    Submit Move    p
    ${response}=    GET On Session    kps    /
    Should Contain    ${response.text}    Pelitilanne: 1 - 0
    Should Contain    ${response.text}    Testaaja: Paperi
    Should Contain    ${response.text}    Kivi

Player Versus Player Waits For Both Moves
    Start Game    a
    Submit Move    k
    ${first_move}=    GET On Session    kps    /
    Should Contain    ${first_move.text}    Pelitilanne: 0 - 0
    Should Contain    ${first_move.text}    Vastustaja, valitse siirtosi.

    Submit Move    s
    ${completed_round}=    GET On Session    kps    /
    Should Contain    ${completed_round.text}    Pelitilanne: 1 - 0
    Should Contain    ${completed_round.text}    Testaaja voitti erän!

Invalid Move Does Not Change The Score
    Start Game    b
    Submit Move    x
    ${response}=    GET On Session    kps    /
    Should Contain    ${response.text}    Valitse kivi, paperi tai sakset.
    Should Contain    ${response.text}    Pelitilanne: 0 - 0

Game Ends After Three Wins With A Two-Point Lead
    Start Game    b
    @{winning_moves}=    Create List    s    k    p
    FOR    ${move}    IN    @{winning_moves}
        Submit Move    ${move}
    END
    ${finished_game}=    GET On Session    kps    /
    Should Contain    ${finished_game.text}    Pelitilanne: 3 - 0
    Should Contain    ${finished_game.text}    Testaaja voitti pelin.
    Should Not Contain    ${finished_game.text}    action="/siirto"

    Submit Move    k
    ${unchanged_game}=    GET On Session    kps    /
    Should Contain    ${unchanged_game.text}    Peli on jo päättynyt.
    Should Contain    ${unchanged_game.text}    Pelitilanne: 3 - 0

Game Continues Until The Two-Point Lead
    Start Game    a
    Play Round    k    s
    Play Round    s    k
    Play Round    k    s
    Play Round    s    k
    Play Round    k    s
    ${close_game}=    GET On Session    kps    /
    Should Contain    ${close_game.text}    Pelitilanne: 3 - 2
    Should Contain    ${close_game.text}    action="/siirto"

    Play Round    k    s
    ${finished_game}=    GET On Session    kps    /
    Should Contain    ${finished_game.text}    Pelitilanne: 4 - 2
    Should Contain    ${finished_game.text}    Testaaja voitti pelin.
    Should Not Contain    ${finished_game.text}    action="/siirto"

Game Requires Both Player Names
    &{form}=    Create Dictionary    pelimuoto=a    ekan_nimi=Testaaja
    ${response}=    POST On Session    kps    /aloita    data=${form}
    ...    allow_redirects=${False}    expected_status=303
    ${page}=    GET On Session    kps    /
    Should Contain    ${page.text}    Syötä toisen pelaajan nimi.
    Should Not Contain    ${page.text}    Pelitilanne:

Player Name Is Escaped In The Game Page
    ${unsafe_name}=    Set Variable    <script>alert(1)</script>
    &{form}=    Create Dictionary    pelimuoto=b    ekan_nimi=${unsafe_name}
    ${response}=    POST On Session    kps    /aloita    data=${form}
    ...    allow_redirects=${False}    expected_status=303
    ${page}=    GET On Session    kps    /
    Should Contain    ${page.text}    &lt;script&gt;alert(1)&lt;/script&gt;
    Should Not Contain    ${page.text}    <script>alert(1)</script>

*** Keywords ***
Start Web Application
    ${process}=    Start Process    uv    run    python    src/web.py    --port    ${PORT}
    ...    cwd=${PROJECT_ROOT}    stdout=DEVNULL    stderr=DEVNULL
    Set Suite Variable    ${WEB_PROCESS}    ${process}
    Create Session    readiness    ${BASE_URL}    max_retries=0
    Wait Until Keyword Succeeds    15 s    1 s    Check Web Application

Stop Web Application
    Terminate Process    ${WEB_PROCESS}

Create Web Session
    Create Session    kps    ${BASE_URL}

Check Web Application
    ${response}=    GET On Session    readiness    /
    Should Be Equal As Integers    ${response.status_code}    200

Start Game
    [Arguments]    ${game_mode}
    IF    $game_mode == "a"
        &{form}=    Create Dictionary    pelimuoto=${game_mode}    ekan_nimi=Testaaja    tokan_nimi=Vastustaja
    ELSE
        &{form}=    Create Dictionary    pelimuoto=${game_mode}    ekan_nimi=Testaaja
    END
    ${response}=    POST On Session    kps    /aloita    data=${form}
    ...    allow_redirects=${False}    expected_status=303
    Should Be Equal As Integers    ${response.status_code}    303

Submit Move
    [Arguments]    ${move}
    &{form}=    Create Dictionary    siirto=${move}
    ${response}=    POST On Session    kps    /siirto    data=${form}
    ...    allow_redirects=${False}    expected_status=303
    Should Be Equal As Integers    ${response.status_code}    303

Play Round
    [Arguments]    ${first_move}    ${second_move}
    Submit Move    ${first_move}
    Submit Move    ${second_move}
