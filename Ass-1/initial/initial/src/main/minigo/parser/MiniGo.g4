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

decl : vardecl | constdecl | typedef | funcdecl ;

vardecl : 'var' (ID ',')* ID (
            
                ((datatype ('=' (expr ',')* expr)?) | ('=' (expr ',')* expr)) 
                |  ('=' arraytype)
                |  (ID '=' objdecl  ) 
            
            ) (SEMI|NEWLINE) ;

constdecl : 'const' ID '=' expr (SEMI|NEWLINE) ;
typedef : 'type' ID (structdecl | interfacedecl);

funcVar: ID ':' (INTLIT | FLOATLIT | STRINGLIT | BOOLLIT | NIL | arraytype | arrayVar) ;
arrayVar: '{' expr (',' expr)* '}' ;

objdecl: ID '{' ( ((funcVar ',')* funcVar) | ) '}'  ;
structdecl : 'struct' '{' ( ID datatype (SEMI|NEWLINE) )* '}' (SEMI|NEWLINE) ;

interfacedecl : 'interface' '{' (ID '(' paramlist? ')' datatype? (SEMI|NEWLINE))* '}' (SEMI|NEWLINE) ;

funcdecl: 'func' ('(' ID ID ')')? ID '(' paramlist? ')' datatype? block ;

paramlist : param (',' param)* ;
param : ID (',' ID)* datatype ;

datatype : 'int' | 'float' | 'boolean' | 'string' | ID | arraytype ;
arraytype : ('[' (INTLIT|ID) ']')+ datatype? multidimarray? ;

multidimarray : '{' (
                        ((multidimarray ',')* multidimarray) 
                      | (( objdecl | expr) (',' (expr | objdecl))*)
                    ) '}' ;


block : '{' stmt* '}' SEMI? ;
blank_id: '_';

stmt : decl | assignstmt | ifstmt | forstmt | breakstmt | continuestmt | returnstmt | callstmt ;
assignstmt : lval (':=' | '+=' | '-=' | '*=' | '/=' | '%=') expr SEMI? ;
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

expr : expr ('*'|'/'|'%') expr
     | expr ('+'|'-') expr
     | expr ('=='|'!='|'<'|'<='|'>'|'>=') expr
     | expr ('&&'|'||') expr
     | '!' expr
     | '(' expr ')'
     | ID
     | ID '(' arglist? ')'
     | ID? arraytype
     | ID arraytype? '.' ID ('(' arglist? ')')?
     | '-'? INTLIT
     | '-'? FLOATLIT
     | STRINGLIT
     | KEYWORD
     | BOOLLIT
     | NIL
     | objdecl ;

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
OPERATOR : '+' | '-' | '*' | '/' | '%' 
         | '==' | '!=' | '<' | '<=' | '>' | '>=' 
         | '&&' | '||' | '!' 
         | ':=' | '+=' | '-=' | '*=' | '/=' | '%=' 
         | '=' | '.';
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
