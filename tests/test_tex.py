from pygments.lexers.markup import TexLexer
from pygments.token import Name


def test_math_macro_with_at_sign():
    tokens = list(TexLexer().get_tokens(r'$\foo@bar_i$'))
    assert tokens[1:3] == [(Name.Variable, r'\foo@bar'), (Name.Builtin, '_')]
