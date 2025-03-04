# Generated from d:/QuangVinh/HCMUT/THIRD-YEAR/PPL/ASS/Ass-1/initial/initial/src/main/minigo/parser/MiniGo.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .MiniGoParser import MiniGoParser
else:
    from MiniGoParser import MiniGoParser

# This class defines a complete listener for a parse tree produced by MiniGoParser.
class MiniGoListener(ParseTreeListener):

    # Enter a parse tree produced by MiniGoParser#program.
    def enterProgram(self, ctx:MiniGoParser.ProgramContext):
        pass

    # Exit a parse tree produced by MiniGoParser#program.
    def exitProgram(self, ctx:MiniGoParser.ProgramContext):
        pass


    # Enter a parse tree produced by MiniGoParser#decl.
    def enterDecl(self, ctx:MiniGoParser.DeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#decl.
    def exitDecl(self, ctx:MiniGoParser.DeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#vardecl.
    def enterVardecl(self, ctx:MiniGoParser.VardeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#vardecl.
    def exitVardecl(self, ctx:MiniGoParser.VardeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#constdecl.
    def enterConstdecl(self, ctx:MiniGoParser.ConstdeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#constdecl.
    def exitConstdecl(self, ctx:MiniGoParser.ConstdeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#typedef.
    def enterTypedef(self, ctx:MiniGoParser.TypedefContext):
        pass

    # Exit a parse tree produced by MiniGoParser#typedef.
    def exitTypedef(self, ctx:MiniGoParser.TypedefContext):
        pass


    # Enter a parse tree produced by MiniGoParser#structdecl.
    def enterStructdecl(self, ctx:MiniGoParser.StructdeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#structdecl.
    def exitStructdecl(self, ctx:MiniGoParser.StructdeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#interfacedecl.
    def enterInterfacedecl(self, ctx:MiniGoParser.InterfacedeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#interfacedecl.
    def exitInterfacedecl(self, ctx:MiniGoParser.InterfacedeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#funcdecl.
    def enterFuncdecl(self, ctx:MiniGoParser.FuncdeclContext):
        pass

    # Exit a parse tree produced by MiniGoParser#funcdecl.
    def exitFuncdecl(self, ctx:MiniGoParser.FuncdeclContext):
        pass


    # Enter a parse tree produced by MiniGoParser#paramlist.
    def enterParamlist(self, ctx:MiniGoParser.ParamlistContext):
        pass

    # Exit a parse tree produced by MiniGoParser#paramlist.
    def exitParamlist(self, ctx:MiniGoParser.ParamlistContext):
        pass


    # Enter a parse tree produced by MiniGoParser#param.
    def enterParam(self, ctx:MiniGoParser.ParamContext):
        pass

    # Exit a parse tree produced by MiniGoParser#param.
    def exitParam(self, ctx:MiniGoParser.ParamContext):
        pass


    # Enter a parse tree produced by MiniGoParser#datatype.
    def enterDatatype(self, ctx:MiniGoParser.DatatypeContext):
        pass

    # Exit a parse tree produced by MiniGoParser#datatype.
    def exitDatatype(self, ctx:MiniGoParser.DatatypeContext):
        pass


    # Enter a parse tree produced by MiniGoParser#arraytype.
    def enterArraytype(self, ctx:MiniGoParser.ArraytypeContext):
        pass

    # Exit a parse tree produced by MiniGoParser#arraytype.
    def exitArraytype(self, ctx:MiniGoParser.ArraytypeContext):
        pass


    # Enter a parse tree produced by MiniGoParser#block.
    def enterBlock(self, ctx:MiniGoParser.BlockContext):
        pass

    # Exit a parse tree produced by MiniGoParser#block.
    def exitBlock(self, ctx:MiniGoParser.BlockContext):
        pass


    # Enter a parse tree produced by MiniGoParser#stmt.
    def enterStmt(self, ctx:MiniGoParser.StmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#stmt.
    def exitStmt(self, ctx:MiniGoParser.StmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#assignstmt.
    def enterAssignstmt(self, ctx:MiniGoParser.AssignstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#assignstmt.
    def exitAssignstmt(self, ctx:MiniGoParser.AssignstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#lval.
    def enterLval(self, ctx:MiniGoParser.LvalContext):
        pass

    # Exit a parse tree produced by MiniGoParser#lval.
    def exitLval(self, ctx:MiniGoParser.LvalContext):
        pass


    # Enter a parse tree produced by MiniGoParser#ifstmt.
    def enterIfstmt(self, ctx:MiniGoParser.IfstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#ifstmt.
    def exitIfstmt(self, ctx:MiniGoParser.IfstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#forstmt.
    def enterForstmt(self, ctx:MiniGoParser.ForstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#forstmt.
    def exitForstmt(self, ctx:MiniGoParser.ForstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#breakstmt.
    def enterBreakstmt(self, ctx:MiniGoParser.BreakstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#breakstmt.
    def exitBreakstmt(self, ctx:MiniGoParser.BreakstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#continuestmt.
    def enterContinuestmt(self, ctx:MiniGoParser.ContinuestmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#continuestmt.
    def exitContinuestmt(self, ctx:MiniGoParser.ContinuestmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#returnstmt.
    def enterReturnstmt(self, ctx:MiniGoParser.ReturnstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#returnstmt.
    def exitReturnstmt(self, ctx:MiniGoParser.ReturnstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#callstmt.
    def enterCallstmt(self, ctx:MiniGoParser.CallstmtContext):
        pass

    # Exit a parse tree produced by MiniGoParser#callstmt.
    def exitCallstmt(self, ctx:MiniGoParser.CallstmtContext):
        pass


    # Enter a parse tree produced by MiniGoParser#expr.
    def enterExpr(self, ctx:MiniGoParser.ExprContext):
        pass

    # Exit a parse tree produced by MiniGoParser#expr.
    def exitExpr(self, ctx:MiniGoParser.ExprContext):
        pass


    # Enter a parse tree produced by MiniGoParser#arglist.
    def enterArglist(self, ctx:MiniGoParser.ArglistContext):
        pass

    # Exit a parse tree produced by MiniGoParser#arglist.
    def exitArglist(self, ctx:MiniGoParser.ArglistContext):
        pass



del MiniGoParser