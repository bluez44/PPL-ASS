# Generated from main/minigo/parser/MiniGo.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .MiniGoParser import MiniGoParser
else:
    from MiniGoParser import MiniGoParser

# This class defines a complete generic visitor for a parse tree produced by MiniGoParser.

class MiniGoVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MiniGoParser#program.
    def visitProgram(self, ctx:MiniGoParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#decl.
    def visitDecl(self, ctx:MiniGoParser.DeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#vardecl.
    def visitVardecl(self, ctx:MiniGoParser.VardeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#vardecl_nor.
    def visitVardecl_nor(self, ctx:MiniGoParser.Vardecl_norContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#vardecl_init.
    def visitVardecl_init(self, ctx:MiniGoParser.Vardecl_initContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#constdecl.
    def visitConstdecl(self, ctx:MiniGoParser.ConstdeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#funcVar.
    def visitFuncVar(self, ctx:MiniGoParser.FuncVarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arrayVar.
    def visitArrayVar(self, ctx:MiniGoParser.ArrayVarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#structLiteral.
    def visitStructLiteral(self, ctx:MiniGoParser.StructLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#structType.
    def visitStructType(self, ctx:MiniGoParser.StructTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#element.
    def visitElement(self, ctx:MiniGoParser.ElementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#method.
    def visitMethod(self, ctx:MiniGoParser.MethodContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#interfaceType.
    def visitInterfaceType(self, ctx:MiniGoParser.InterfaceTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#prototype.
    def visitPrototype(self, ctx:MiniGoParser.PrototypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#funcname.
    def visitFuncname(self, ctx:MiniGoParser.FuncnameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#reciver.
    def visitReciver(self, ctx:MiniGoParser.ReciverContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#recType.
    def visitRecType(self, ctx:MiniGoParser.RecTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#funcdecl.
    def visitFuncdecl(self, ctx:MiniGoParser.FuncdeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#methoddecl.
    def visitMethoddecl(self, ctx:MiniGoParser.MethoddeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#paramlist.
    def visitParamlist(self, ctx:MiniGoParser.ParamlistContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#paramdecl.
    def visitParamdecl(self, ctx:MiniGoParser.ParamdeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#ids.
    def visitIds(self, ctx:MiniGoParser.IdsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#datatype.
    def visitDatatype(self, ctx:MiniGoParser.DatatypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#intType.
    def visitIntType(self, ctx:MiniGoParser.IntTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#floatType.
    def visitFloatType(self, ctx:MiniGoParser.FloatTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#boolType.
    def visitBoolType(self, ctx:MiniGoParser.BoolTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#stringType.
    def visitStringType(self, ctx:MiniGoParser.StringTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#voidType.
    def visitVoidType(self, ctx:MiniGoParser.VoidTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#dimenstype.
    def visitDimenstype(self, ctx:MiniGoParser.DimenstypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arrayType.
    def visitArrayType(self, ctx:MiniGoParser.ArrayTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arrayLiteral.
    def visitArrayLiteral(self, ctx:MiniGoParser.ArrayLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#multidimarray.
    def visitMultidimarray(self, ctx:MiniGoParser.MultidimarrayContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#block.
    def visitBlock(self, ctx:MiniGoParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#stmt.
    def visitStmt(self, ctx:MiniGoParser.StmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#assignStmt.
    def visitAssignStmt(self, ctx:MiniGoParser.AssignStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#lval.
    def visitLval(self, ctx:MiniGoParser.LvalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#ifStmt.
    def visitIfStmt(self, ctx:MiniGoParser.IfStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#then.
    def visitThen(self, ctx:MiniGoParser.ThenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#forStmt.
    def visitForStmt(self, ctx:MiniGoParser.ForStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#forBasic.
    def visitForBasic(self, ctx:MiniGoParser.ForBasicContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#forStep.
    def visitForStep(self, ctx:MiniGoParser.ForStepContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#forStepInitialization.
    def visitForStepInitialization(self, ctx:MiniGoParser.ForStepInitializationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#forEach.
    def visitForEach(self, ctx:MiniGoParser.ForEachContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#breakStmt.
    def visitBreakStmt(self, ctx:MiniGoParser.BreakStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#continueStmt.
    def visitContinueStmt(self, ctx:MiniGoParser.ContinueStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#returnStmt.
    def visitReturnStmt(self, ctx:MiniGoParser.ReturnStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arrayAccess.
    def visitArrayAccess(self, ctx:MiniGoParser.ArrayAccessContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arrayCell.
    def visitArrayCell(self, ctx:MiniGoParser.ArrayCellContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arrayCellArr.
    def visitArrayCellArr(self, ctx:MiniGoParser.ArrayCellArrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#funcCall.
    def visitFuncCall(self, ctx:MiniGoParser.FuncCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#fieldAccess.
    def visitFieldAccess(self, ctx:MiniGoParser.FieldAccessContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#fieldAccessRecv.
    def visitFieldAccessRecv(self, ctx:MiniGoParser.FieldAccessRecvContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#literal.
    def visitLiteral(self, ctx:MiniGoParser.LiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#methCall.
    def visitMethCall(self, ctx:MiniGoParser.MethCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#methCallRecv.
    def visitMethCallRecv(self, ctx:MiniGoParser.MethCallRecvContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#compare_op.
    def visitCompare_op(self, ctx:MiniGoParser.Compare_opContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#expr.
    def visitExpr(self, ctx:MiniGoParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprOr.
    def visitExprOr(self, ctx:MiniGoParser.ExprOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprAnd.
    def visitExprAnd(self, ctx:MiniGoParser.ExprAndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprCmp.
    def visitExprCmp(self, ctx:MiniGoParser.ExprCmpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprAdd.
    def visitExprAdd(self, ctx:MiniGoParser.ExprAddContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprMul.
    def visitExprMul(self, ctx:MiniGoParser.ExprMulContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprUnary.
    def visitExprUnary(self, ctx:MiniGoParser.ExprUnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprPostfix.
    def visitExprPostfix(self, ctx:MiniGoParser.ExprPostfixContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#exprPostfixTail.
    def visitExprPostfixTail(self, ctx:MiniGoParser.ExprPostfixTailContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#left_paren.
    def visitLeft_paren(self, ctx:MiniGoParser.Left_parenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#right_paren.
    def visitRight_paren(self, ctx:MiniGoParser.Right_parenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniGoParser#arglist.
    def visitArglist(self, ctx:MiniGoParser.ArglistContext):
        return self.visitChildren(ctx)



del MiniGoParser