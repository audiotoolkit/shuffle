# Tool configuration and guide metadata. Editorial text lives in editorial_v9.py and guides/.
TOOLS = {'word-finder': ('Word Finder',
                 'Find English words by letters, length, spelling pattern and more.',
                 'finder',
                 'Find the word you need',
                 'Enter your available letters, or leave the letter box empty and select at least one spelling or length filter. '
                 'Use the length, starts with, ends with, contains, required letters and excluded letters filters together.',
                 'If you have C, A, R, T and S, try CARTS for five letters or STAR, CART and RATS for four. A wildcard can stand '
                 'for a missing letter.',
                 'A word finder is useful for word games, writing and vocabulary practice. If you know the first or last letter, '
                 'use that information before sorting the results. If you are working with tiles, enter each available tile once '
                 'so the search respects the number of copies.',
                 'How do I find words with specific letters?|Use Contains for an exact sequence or Include for letters in any '
                 'order.|Can I use a blank tile?|Yes. Enter a question mark, a space or an underscore. Up to three blanks are '
                 'supported.'),
 'word-unscrambler': ('Word Unscrambler',
                      'Turn mixed-up letters into real words of different lengths.',
                      'finder',
                      'Unscramble letters into words',
                      'Type the letters exactly as you have them. Choose a length if the answer must fit a fixed number of '
                      'spaces. Sort by length, alphabetically or base score.',
                      'The letters LISTEN can make SILENT, ENLIST, INLETS and LISTEN, as well as shorter words such as LINE and '
                      'TIES.',
                      'Look for small groups of letters that often appear together, such as TH, SH and CH. Try a common ending '
                      'like ED or ING when the letters allow it. The tool does not let you use a letter more often than it '
                      'appears in your rack.',
                      'Does the unscrambler use all letters?|Not by default. Check Use all letters to see exact anagrams.|Can I '
                      'find shorter words?|Yes. Leave length on Any to see smaller words from the same letters.'),
 'anagram-solver': ('Anagram Solver',
                    'Rearrange every letter to find exact single-word anagrams.',
                    'anagram',
                    'Solve an anagram',
                    'Enter the full set of letters. This tool requires every tile to be used, so each result has the same length '
                    'as the input. Use filters if part of the spelling is known.',
                    'EARTH can become HEART. The letters BELOW can become ELBOW. Repeated letters must stay repeated in the '
                    'result.',
                    'An anagram changes the order of letters without adding or removing any. A general unscrambler can also '
                    'return shorter words, but an exact anagram solver is better for a puzzle that requires every letter. This '
                    'tool returns single words, not phrases.',
                    'Are phrases supported?|No. This version searches single words.|What if there are no anagrams?|Check the '
                    'spelling and count of each letter. Some letter sets do not form a word in our list.'),
 '9-letter-word-solver': ('9 Letter Word Solver',
                          'Solve a nine-letter puzzle and discover shorter words using the same tiles.',
                          'nine-solver',
                          'Solve your nine-letter puzzle',
                          'Enter nine letters in any order. If your newspaper puzzle has a required center letter, select its '
                          'tile or enter it in Required center letter. Results are between four and nine letters long.',
                          'ADVENTURE has nine letters, including two Es. A shorter answer such as VENT uses only tiles from the '
                          'original set. If E is required, every result must contain E.',
                          'Nine-letter target puzzles normally ask you to find a word that uses all nine tiles and as many '
                          'shorter words as possible. Some newspapers use different minimum lengths or dictionaries. Check your '
                          'puzzle rules before accepting a word.',
                          'Can the center letter be required?|Yes. Select a tile or enter a single letter in Required center '
                          'letter.|Can I limit results to nine letters?|Yes. Select nine letters in the length menu.'),
 '5-letter-word-finder': ('5 Letter Word Finder',
                          'Find five-letter words from a set of letters or a known pattern.',
                          'finder',
                          'Find a word with five letters',
                          'The length is set to five. Enter known letters, a prefix, suffix or pattern. Leave other fields empty '
                          'if you are unsure.',
                          'A pattern such as S?A?E can match words like SCALE, SHARE and STATE. Check the known positions rather '
                          'than just the letters.',
                          'Five-letter words appear in many daily puzzles. When some letters are confirmed, the fastest way to '
                          'narrow the list is to fix their positions and exclude letters you already know cannot appear. For '
                          'full color feedback use the Wordle Solver.',
                          'Can I use this for Wordle?|Yes for simple filters. Use the dedicated solver to handle exact green, '
                          'yellow and gray feedback.|Can a letter repeat?|Yes. Words with repeated letters are allowed unless '
                          'your rack or feedback rules prevent them.'),
 'crossword-solver': ('Crossword Pattern Solver',
                      'Find words that fit a crossword answer length and known letters.',
                      'finder',
                      'Fill in the missing letters',
                      'Use the Pattern box. Type a question mark for each missing letter. For example, enter C?T for a '
                      'three-letter answer. You can also filter by length.',
                      '?A?E can match CAKE, GAME, LATE and many others. The clue tells you which answer makes sense.',
                      'A crossword answer must fit both the clue and the crossing letters. This tool matches spelling patterns, '
                      'not clue meaning. If your answer has several words, search each part separately or use another crossing '
                      'letter.',
                      'Can I type an entire clue?|No. This tool matches letters, not clue text.|What if there are too many '
                      'results?|Add another known crossing letter or use the correct answer length.'),
 'scrabble-word-finder': ('Scrabble Word Finder',
                          'Find words from tiles and compare their basic English letter scores.',
                          'finder',
                          'Find playable word ideas',
                          'Enter the tiles you have and add a question mark for a blank. Sort by score to compare the value of '
                          'different spellings. Check any candidate in your game’s own dictionary.',
                          'The word QUIZ has a base score of 22: Q is 10, U is 1, I is 1 and Z is 10. A blank used for Z would '
                          'contribute zero points.',
                          'A high-scoring word is not always the best move. Board position, bonus squares, tiles left on your '
                          'rack and the next player’s options also matter. This tool does not read the board or calculate '
                          'premium-square bonuses.',
                          'Is this an official Scrabble dictionary?|No. The general word list is not an official tournament '
                          'list.|Are blank tiles scored?|A blank used in a result is worth zero. Board bonuses and bingo points '
                          'are not included.'),
 'words-with-friends-helper': ('Words With Friends Word Finder',
                               'Explore possible words from your available letters.',
                               'finder',
                               'Find possible tile words',
                               'Enter your tiles and choose any known starting or ending letters from the board. Browse the '
                               'results by length or alphabetically.',
                               'If your rack contains T, R, A, I, N, S and E, words such as TRAIN, STARE and RETAINS may be '
                               'useful ideas.',
                               'Words With Friends has its own dictionary, letter values and board rules. Our search uses a '
                               'general English list and Words With Friends base letter values. Verify words and actual scores '
                               'in the game.',
                               'Are scores the same as Words With Friends?|Yes, the displayed points use Words With Friends base '
                               'letter values, excluding board bonuses.|Can I add a board letter?|Yes. Include it in the rack, '
                               'then use a prefix, suffix or pattern if its position is known.'),
 'word-checker': ('Word Checker',
                  'Check whether a word appears in our general English word list.',
                  'checker',
                  'Check a spelling',
                  'Type one word without spaces or punctuation and select Search. The result tells you if that spelling is in '
                  'our list.',
                  'APPLE and APPLES are separate spellings and can both be checked. A word missing from the list is not '
                  'necessarily incorrect English.',
                  'A spell-checker list helps identify familiar English spellings. It is not the same as a complete dictionary '
                  'with definitions, nor is it a tournament word list.',
                  'Does a missing word mean it is invalid?|No. The dataset may omit a valid word.|Can I check official game '
                  'eligibility?|Use the game’s own dictionary for that decision.'),
 'word-score-calculator': ('Word Score Calculator',
                           'Calculate the basic English Scrabble letter value of a word.',
                           'score',
                           'Calculate base letter points',
                           'Type a word and choose Search. The tool adds the standard English Scrabble value for each letter, '
                           'before board bonuses.',
                           'HELLO is worth 8 base points: H 4, E 1, L 1, L 1, O 1. The number changes if a blank tile replaces a '
                           'letter.',
                           'Base scores are useful for comparing words before choosing a place on the board. A premium square or '
                           'a seven-tile play can change the actual game score. The calculator does not simulate those rules or '
                           'other game scoring systems.',
                           'Does the calculator validate words?|No. It calculates letters only. Use Word Checker to check the '
                           'general list.|Are double-word squares included?|No. Only base letter values are shown.'),
 'random-word-generator': ('Random Word Generator',
                           'Generate a random set of English words for games, writing and practice.',
                           'random',
                           'Generate random words',
                           'Choose a word length and how many words you want. Add optional letters or spelling filters. Select '
                           'Generate to generate a new sample.',
                           'Try ten five-letter words for a spelling quiz or choose longer words as writing prompts.',
                           'Random words are useful for classroom exercises, charades and creative writing. A random sample from '
                           'a broad spelling list may contain unusual or mature vocabulary. Review the results before sharing '
                           'them with children.',
                           'Are results different each time?|They are randomly sampled, so repeated runs can differ.|Can I '
                           'choose a theme?|Not by meaning in this version. You can filter by spelling and length.'),
 'jumble-solver': ('Jumble Solver',
                   'Rearrange a mixed-up set of letters to solve single-word jumbles.',
                   'anagram',
                   'Solve scrambled letters',
                   'Enter one scrambled word at a time. All the letters are used in every result. Use a known first or last '
                   'letter if the puzzle gives you a clue.',
                   'TAC becomes CAT or ACT. RAEHT can become HEART or EARTH.',
                   'A jumble puzzle may contain several separate words, followed by a final phrase or joke. Solve each letter '
                   'group first. This tool finds single-word anagrams and does not supply copyrighted daily puzzle answers or '
                   'reconstruct the final phrase automatically.',
                   'Can I solve several jumbles?|Yes. Search each group separately.|Does this provide today’s newspaper '
                   'answer?|No. Enter the letters you have to solve your own puzzle.'),
 'word-maker': ('Word Maker',
                'Make longer and shorter words from the letters you have.',
                'finder',
                'Make words from letters',
                'Enter your letters and leave length on Any to discover as many different word lengths as possible. Use Include '
                'to require specific letters.',
                'The letters GARDEN can make GARDEN, DANGER, RANGE, GEAR and READ.',
                'Word making is a good way to build vocabulary and practice spelling. Start with smaller words, then add a tile '
                'or change the letter order to explore new combinations. The tool checks the number of each letter in the rack.',
                'Can I use a letter twice?|Only if your rack contains two copies or a wildcard.|Can I choose a maximum '
                'length?|Use the length field for an exact length or leave it open for all lengths.'),
 'word-pattern-finder': ('Word Pattern Finder',
                         'Search words by exact letter positions, missing letters and spelling patterns.',
                         'finder',
                         'Search a letter pattern',
                         'Use ? for an unknown letter in the Pattern box. For example, A??LE means an A, two unknown letters, L '
                         'and E. Add another filter if needed.',
                         'A??LE matches APPLE and other words with exactly that structure. It does not match longer words that '
                         'only contain those letters.',
                         'Patterns are helpful when you know the position of letters rather than just their presence. A contains '
                         'filter looks for a continuous sequence anywhere in a word, while a pattern describes the whole word.',
                         'What does a question mark mean?|It stands for exactly one unknown letter.|Does the pattern need to '
                         'cover the whole word?|Yes. Its length determines the word length.')}
ARTICLES = {'how-to-unscramble-words': ('How to Unscramble Words: A Simple Step-by-Step Guide',
                             'Learn to spot useful letter groups, common endings and possible words.',
                             'Word skills',
                             []),
 'how-to-play-nine-letter-word-puzzles': ('How to Play a Nine Letter Word Puzzle',
                                          'Learn the rules of target puzzles, word wheels and nine-letter challenges.',
                                          'Word games',
                                          []),
 'wordle-green-yellow-gray-explained': ('Wordle Colors Explained: Green, Yellow and Gray',
                                        'Understand how letter feedback narrows a five-letter puzzle.',
                                        'Wordle',
                                        []),
 'best-wordle-starting-words': ('How to Choose a Good Wordle Starting Word',
                                'Pick a first guess that tests useful letters and gives you information.',
                                'Wordle',
                                []),
 'scrabble-letter-values': ('Scrabble Letter Values and How Word Scores Work',
                            'Learn the standard English tile values, blanks and board bonuses.',
                            'Scrabble',
                            []),
 'words-with-q-without-u': ('Words With Q Without U: What to Know',
                            'Explore unusual Q spellings and learn why game dictionaries matter.',
                            'Word skills',
                            []),
 'anagram-vs-unscrambler': ('Anagram Solver vs Word Unscrambler: What Is the Difference?',
                            'Understand when to use an exact anagram search or a general word search.',
                            'Word skills',
                            []),
 'how-to-solve-crossword-patterns': ('How to Solve Crossword Clues With Missing Letters',
                                     'Learn to combine crossing letters with clue meaning.',
                                     'Word games',
                                     []),
 'word-game-dictionary-rules': ('Why Word Games Use Different Dictionaries',
                                'Learn why a word can be accepted in one game and rejected in another.',
                                'Word skills',
                                []),
 'five-letter-word-patterns': ('Five-Letter Word Patterns That Help You Solve Puzzles',
                               'Practice prefixes, endings and exact-position searches.',
                               'Word skills',
                               []),
 'how-to-improve-vocabulary-with-word-games': ('How to Improve Your Vocabulary With Word Games',
                                               'Practice spelling, letter patterns and recall with short word-game activities.',
                                               'Word skills',
                                               []),
 'how-to-use-word-finder-filters': ('How to Use Word Finder Filters',
                                    'Learn the difference between contains, include, excludes and patterns.',
                                    'Word skills',
                                    []),
 'words-with-double-letters-guide': ('How to Find English Words With Double Letters',
                                     'Learn the difference between adjacent double letters and repeated letters in English '
                                     'words.',
                                     'Word skills',
                                     []),
 'nine-letter-words-vocabulary': ('Common Nine-Letter Words for Spelling and Puzzle Practice',
                                  'Practice familiar nine-letter spellings, repeated letters, patterns and full-rack puzzles.',
                                  'Word skills',
                                  [])}
