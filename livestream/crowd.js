// Erfundenes Publikum: Namen und Texte, ohne Bezug zu echten Personen.
const CROWD = {
  first: 'lena mika jonas aylin finn emre sofia noah mila ben zoe can luis hanna tarik nele paul amira leo ida samir jule max elif tom ronja karim pia nico yara'.split(' '),
  tail: ['_', '.live', '04', '_xo', '77', 'chen', '.mp3', '_nord', '2k', 'mond', '.foto', '_ruhr', '99', 'keks', '_real', 'wolke'],
  chat: [
    'Hallooo', 'Grüße aus Köln', 'Grüße aus Wien', 'endlich live!', 'bin neu hier, hi', 'was geht ab', 'hahaha', 'ich kann nicht mehr 😂',
    'grüß mich mal bitte', 'der Ton ist super', 'wo bist du gerade?', 'wie lange machst du heute?', 'beste Stimmung hier', 'wow so viele Leute',
    'erste Reihe 🙌', 'mega', 'sag mal was zu morgen', 'kannst du das nochmal zeigen?', 'schaue gerade beim Kochen zu', 'eigentlich müsste ich lernen',
    'mach das öfter', 'sieht richtig gut aus', 'ich feier das', 'warte was', 'Grüße aus der Schweiz', 'meine Schwester guckt auch zu', 'wie war dein Tag?',
    'gerade erst reingekommen, was hab ich verpasst?', 'stark', 'haha ja genau', 'ok das war gut', '🔥🔥🔥', '👏👏', 'bitte noch nicht aufhören',
    'das Licht ist schön', 'wer guckt noch vom Bett aus?', 'ich auch', 'same', 'Hallo aus Hamburg', 'stimmt', 'kann das jemand clippen?', 'nächstes Mal wieder!'
  ],
  ask: ['Was hat dich heute zum Lachen gebracht?', 'Wie hast du mit dem Ganzen angefangen?', 'Welchen Song hörst du gerade ständig?', 'Was ist dein Plan fürs Wochenende?',
    'Was würdest du deinem jüngeren Ich sagen?', 'Kaffee oder Tee?', 'Wohin geht deine nächste Reise?', 'Was kannst du richtig schlecht?', 'Wann kommt der nächste Stream?'],
  cheer: ['JAAAA', 'LET’S GO', '👏👏👏👏', 'wooooow', 'so gut!!', 'Applaus!', '🔥🔥🔥🔥', 'Gänsehaut', 'haha stark'],
  // Antworten auf Nachrichten, die man selbst schreibt
  reply: [
    [/\b(hallo|hi|hey|moin|servus|willkommen)\b/i, ['hiii', 'Hallo!', 'heyyy', 'moin moin', 'hallo hallo 🙌']],
    [/\b(danke|dankeschön)\b/i, ['gerne!', 'immer doch', 'wir danken dir', '🫶']],
    [/\b(tschüss|ciao|bye|gute nacht)\b/i, ['neeein', 'bleib noch', 'ciao!', 'bis zum nächsten Mal', 'gute Nacht']],
    [/\?/, ['ja!', 'nein haha', 'auf jeden Fall', 'gute Frage', 'kommt drauf an', 'ich sag ja', 'niemals']],
    [/./, ['true', 'haha', 'genau das', 'fühl ich', 'okay wow', 'erzähl mehr']]
  ]
};
