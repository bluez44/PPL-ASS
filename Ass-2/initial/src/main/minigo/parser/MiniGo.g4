// Student's ID: 2213982

grammar MiniGo;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    text = self.text

    if hasattr(self, 'lastTokenType'): 
        if self.type == self.NEWLINE:
            if (self.lastTokenType in {self.ID, self.INTLIT, self.FLOATLIT, self.STRINGLIT,  self.RBRACE, self.BOOLLIT, self.NIL, self.BREAK, self.CONTINUE, self.RETURN}) or (self.lastTokenText in {'string', 'int', 'float', 'boolean'}) :
                self.type = self.SEMI
                self.text = ';'
            else:            
                index = self._input.index
                self._input.seek(index) 
                return self.nextToken()  

    if self.type == self.NEWLINE: 
        index = self._input.index
        self._input.seek(index) 
        return self.nextToken()  

    self.lastTokenType = self.type  
    self.lastTokenText = self.text

    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}


// ? ----------------------------------- PARSER RULE -----------------------------------
program : decl+ EOF ;

decl : vardecl | constdecl | typedef | funcdecl | methoddecl;

vardecl : 'var' (vardecl_nor|vardecl_array|vardecl_obj) (SEMI|NEWLINE) ;

vardecl_nor: ids ((datatype ('=' (expr ',')* expr)?) | ('=' (expr ',')* expr));
vardecl_array: ids '=' arraylit;
vardecl_obj: ids '=' structtype;

constdecl : 'const' ID '=' expr (SEMI|NEWLINE) ;
typedef : 'type' ID (structdecl | interfacedecl);

funcVar: ID ':' (INTLIT | FLOATLIT | STRINGLIT | BOOLLIT | NIL | arraylit | arrayVar) ;
arrayVar: '{' expr (',' expr)* '}' ;

structtype: ID '{' ( ((funcVar ',')* funcVar) | ) '}'  ;
structdecl : 'struct' '{' ( ID datatype (SEMI|NEWLINE) )* '}' (SEMI|NEWLINE) ;

interfacedecl : 'interface' '{' prototype* '}' (SEMI|NEWLINE) ;
prototype: ID '(' paramlist? ')' datatype? (SEMI|NEWLINE);

funcdecl: 'func' ID '(' paramlist? ')' datatype? block;
methoddecl: 'func' '(' (ID ID ',')* ID ID ')' ID '(' paramlist? ')' datatype? block;

paramlist : paramdecl (',' paramdecl)* ;
paramdecl : ids datatype ;
ids: ID (',' ID)*;

datatype : inttype | floattype | booltype | stringtype | voidtype | ID | arraytype | structtype ;
inttype: 'int';
floattype: 'float';
booltype: 'boolean';
stringtype: 'string';
voidtype: 'void';
arraytype: ('[' (INTLIT|ID) ']')+ datatype;

arraylit : ('[' (INTLIT|ID) ']')+ datatype? multidimarray? ;
multidimarray : '{' (
                        ((multidimarray ',')* multidimarray) 
                      | ( expr (',' expr)*)
                    ) '}' ;


block : '{' stmt* '}' SEMI? ;
blank_id: '_';

stmt : decl | assignstmt | ifstmt | forstmt | breakstmt | continuestmt | returnstmt | callstmt ;
assignstmt : lval (ASS_OP | ADD_ASS_OP | SUB_ASS_OP | MUL_ASS_OP | DIV_ASS_OP | MOD_ASS_OP) expr SEMI? ;
lval : 
       ID 
     | expr 
     | ID '.' ID ;
ifstmt : 'if'  expr block ('else' 'if' expr block)* ('else' block)? ;
forstmt : 'for' (
                    (assignstmt ';' expr ';' assignstmt) 
                    | expr 
                    | ((ID|blank_id) ',' (ID|blank_id) ':=' 'range' ID)
                ) 
            block ;
breakstmt : 'break' SEMI? ;
continuestmt : 'continue' SEMI? ;
returnstmt : 'return' expr? SEMI? ;
// objreturn :  ID '{' (ID ':' expr ',')* ID ':' expr '}' ;
// arrayreturn: ('[' INTLIT ']')+ multidimarray? ;
callstmt : ID ('.' ID)? '(' arglist? ')' (SEMI|NEWLINE)? ;

term: '-'? INTLIT
      | '-'? FLOATLIT
      | BOOLLIT
      | STRINGLIT
      | NIL ;

expr : expr (MUL_OP|DIV_OP|MOD_OP) expr
     | expr (ADD_OP|SUB_OP) expr
     | expr (EQ_OP|NEQ_OP|LT_OP|LTEQ_OP|GT_OP|GTEQ_OP) expr
     | expr (AND_OP|OR_OP|NOT_OP) expr
     | '(' expr ')'
     | ID
     | ID '(' arglist? ')'
     | ID? arraylit
     | ID arraylit? '.' ID ('(' arglist? ')')?
     | term
     | structtype ;

arglist : expr (',' expr)* ;


// ? ----------------------------------- LEXER RULE -----------------------------------
RETURN: 'return' ;
BREAK : 'break' ;
CONTINUE : 'continue' ;
NIL : 'nil' ;
BOOLEAN: 'boolean';
BOOLLIT : 'true' | 'false' ;
KEYWORD: 'if' | 'else' | 'for' | 'func' | 'type' | 'struct' 
        | 'interface' | 'string' | 'int' | 'float' |  'var' 
        | 'const' |  'range' | RETURN | BREAK | CONTINUE | NIL | BOOLLIT | BOOLEAN;
ID : [a-zA-Z_][a-zA-Z0-9_]* ;

ADD_OP: '+';
SUB_OP: '-';
MUL_OP: '*';
DIV_OP: '/';
MOD_OP: '%';
EQ_OP: '==';
NEQ_OP: '!=';
LT_OP: '<';
LTEQ_OP: '<=';
GT_OP: '>';
GTEQ_OP: '>=';
AND_OP: '&&';
OR_OP: '||';
NOT_OP: '!';
ASS_OP: ':=';
ADD_ASS_OP: '+=';
SUB_ASS_OP: '-=';
MUL_ASS_OP: '*=';
DIV_ASS_OP: '/=';
MOD_ASS_OP: '%=';
INIT_OP: '=';
ASSETS_OP: '.';
OPERATOR : ADD_OP | SUB_OP | MUL_OP | DIV_OP | MOD_OP 
         | EQ_OP | NEQ_OP | LT_OP | LTEQ_OP | GT_OP | GTEQ_OP 
         | AND_OP | OR_OP | NOT_OP 
         | ASS_OP | ADD_ASS_OP | SUB_ASS_OP | MUL_ASS_OP | DIV_ASS_OP | MOD_ASS_OP 
         | INIT_OP | ASSETS_OP;

INTLIT:  '0'
       | [1-9][0-9]* 
       | '0'('b'|'B')[01]+ 
       | '0'('o'|'O')[0-7]+ 
       | '0'('x'|'X')[0-9a-fA-F]+ ;
FLOATLIT : [0-9]+ '.' [0-9]* (('e'|'E') ('+'|'-')? [0-9]+)? ;

fragment ESCAPE_SEQUENCE : '\\' [ntr"\\] ;

STRINGLIT : '"' ( ~["\\\n] | ESCAPE_SEQUENCE )* '"' ;

UNCLOSE_STRING: '"' (~["\\\n] | ESCAPE_SEQUENCE)* {raise UncloseString(self.text[:-1])};
ILLEGAL_ESCAPE : '"' ( ~["\\] | ESCAPE_SEQUENCE )* '\\' . ;
LBRACE : '{' ;
RBRACE : '}' ;
SEMI: ';';
SEPARATOR : '(' | ')' 
          | '[' | ']' 
          | '{' | '}' 
          | ',' 
          | ';';
WS : [ \t\r\f]+ -> skip ;
COMMENT : ('//' ~[\n]* | '/*'+ .*? '*/' | '*/'+) -> skip ;
NEWLINE : '\n';
// UNCLOSE_COMMENT : '/*' .*? 'a';
ERROR_CHAR : . ;