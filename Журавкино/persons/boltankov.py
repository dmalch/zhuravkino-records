# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ivan_daniilovich_boltankov",
       mention("r1:Журавкино/57-7-81/1903/marriage/9/groom", "ivan_daniilovich_boltankov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/107/person", "ivan_daniilovich_boltalkov"),
       name=Name(aliases=["Болталков"]))
