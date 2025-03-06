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

decl : vardecl | constdecl | structType | interfaceType | funcdecl | methoddecl;

vardecl : (vardecl_nor | vardecl_init) SEMI? ;

vardecl_nor: 'var' ID datatype ('=' expr)?;
vardecl_init: 'var' ID '=' expr;
// vardecl_array: ID ((arrayType ('=' arrayLiteral)?) | ('=' arrayLiteral));
// vardecl_obj: ID ((ID ('=' structLiteral)?) | ('=' structLiteral));

constdecl : 'const' ID datatype? '=' expr SEMI? ;
// typedef : 'type' ID (structType | interfaceType);

funcVar: ID ':' expr  ;
arrayVar: '{' expr (',' expr)* '}' ;

structLiteral: ID '{' ( ((funcVar ',')* funcVar) | ) '}'  ;
structType : 'type' ID 'struct' '{' element* method* '}' SEMI? ;
element: ID datatype SEMI?;
method: methoddecl SEMI?;


interfaceType : 'type' ID 'interface' '{' prototype* '}' SEMI? ;
prototype: ID '(' paramlist? ')' datatype? SEMI?;

funcname: ID;
reciver: ID;
recType: ID;
funcdecl: 'func' funcname '(' paramlist? ')' datatype? block;
methoddecl: 'func' '(' reciver recType ')' funcname '(' paramlist? ')' datatype? block;

paramlist : paramdecl (',' paramdecl)* ;
paramdecl : ids datatype ;
ids: ID (',' ID)*;

datatype : intType | floatType | boolType | stringType | voidType | arrayType | ID ;
intType: 'int';
floatType: 'float';
boolType: 'boolean';
stringType: 'string';
voidType: 'void';
dimenstype: INTLIT|ID;
arrayType: ('[' dimenstype ']')+ datatype;

arrayAccess: ('[' INTLIT ']')+;
arrayCell: arrayCellArr arrayAccess;
arrayCellArr: '(' expr ')'
            | ID
            | funcCall
            | '(' fieldAccess ')'
            | '(' methCall ')';
arrayLiteral : ('[' dimenstype ']')+ datatype multidimarray ;
multidimarray : '{' (
                        ((multidimarray ',')* multidimarray) 
                      | ( expr (',' expr)*)
                    ) '}' ;


block : '{' stmt* '}' SEMI? ;
// blank_id: '_';

stmt : block | decl | assignStmt | ifStmt | forStmt | breakStmt | continueStmt | returnStmt | methCall | funcCall;
assignStmt : lval (ASS_OP | ADD_ASS_OP | SUB_ASS_OP | MUL_ASS_OP | DIV_ASS_OP | MOD_ASS_OP) expr SEMI? ;
lval : ID 
     | arrayCell 
     | fieldAccess
;
ifStmt : 'if' '(' expr ')' then ('else' stmt)? ;
then: stmt;

forStmt : 'for' (forBasic|forStep|forEach) SEMI?;
forBasic: expr block;
forStep: forStepInitialization ';' expr ';' assignStmt block;
forStepInitialization: assignStmt|vardecl;
forEach: ID ',' ID ':=' 'range' expr block;

breakStmt : 'break' SEMI? ;
continueStmt : 'continue' SEMI? ;
returnStmt : 'return' expr? SEMI? ;
// objreturn :  ID '{' (ID ':' expr ',')* ID ':' expr '}' ;
// arrayreturn: ('[' INTLIT ']')+ multidimarray? ;

funcCall: ID '(' arglist? ')' SEMI?;

fieldAccess: fieldAccessRecv ACCESS_OP ID SEMI?;
fieldAccessRecv: '(' expr ')'
                 | funcCall
                 | arrayCell
                 | ID
                 | '(' methCall ')';


term: SUB_OP? INTLIT
      | SUB_OP? FLOATLIT
      | BOOLLIT
      | STRINGLIT
      | NIL 
      | ID;
methCall : methCallRecv ACCESS_OP ID '(' arglist? ')' SEMI? ;

methCallRecv : '(' expr ')'
        | funcCall
        | arrayCell
        | ID
        | fieldAccess;

expr : expr (MUL_OP|DIV_OP|MOD_OP) expr
     | expr (ADD_OP|SUB_OP) expr
     | expr (EQ_OP|NEQ_OP|LT_OP|LTEQ_OP|GT_OP|GTEQ_OP) expr
     | expr (AND_OP|OR_OP) expr
     | NOT_OP expr
     | '(' expr ')'
     | term
     | arrayLiteral
     | structLiteral 
     | methCall 
     | methCallRecv 
     | fieldAccessRecv
     | arrayCellArr;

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
ACCESS_OP: '.';
OPERATOR : ADD_OP | SUB_OP | MUL_OP | DIV_OP | MOD_OP 
         | EQ_OP | NEQ_OP | LT_OP | LTEQ_OP | GT_OP | GTEQ_OP 
         | AND_OP | OR_OP | NOT_OP 
         | ASS_OP | ADD_ASS_OP | SUB_ASS_OP | MUL_ASS_OP | DIV_ASS_OP | MOD_ASS_OP 
         | INIT_OP | ACCESS_OP;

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