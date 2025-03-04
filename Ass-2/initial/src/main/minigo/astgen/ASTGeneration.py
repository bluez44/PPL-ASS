from MiniGoVisitor import MiniGoVisitor
from MiniGoParser import MiniGoParser
from functools import reduce
from AST import *

class ASTGeneration(MiniGoVisitor):
    def visitProgram(self,ctx:MiniGoParser.ProgramContext):
        return Program(reduce(lambda x, y: x + y, [self.visit(i) for i in ctx.decl()], [])  )
    
    def visitDecl(self,ctx:MiniGoParser.DeclContext):
        
        print('ctx.getChildCount()', ctx.getChild(0).getText())
        
        return self.visit(ctx.getChild(0))
    
    def visitParamlist(self, ctx: MiniGoParser.ParamlistContext):
        return reduce(lambda x, y: x + y, [self.visit(param) for param in ctx.paramdecl()])
        
    def visitParamdecl(self, ctx: MiniGoParser.ParamdeclContext):
        ids = self.visit(ctx.ids())
        datatype = self.visit(ctx.datatype())
        
        return [ParamDecl(name, datatype) for name in ids]

    def visitIds(self, ctx: MiniGoParser.IdsContext):
        return list(map(lambda id : id.getText(), ctx.ID()))

    def visitFuncdecl(self, ctx: MiniGoParser.FuncdeclContext):
        name = ctx.ID().getText()
        params = self.visit(ctx.paramlist()) if ctx.paramlist() else []
        # print(params)
        retType = self.visit(ctx.datatype()) if ctx.datatype() else VoidType()
        body = Block([self.visit(stmt).getText() for stmt in ctx.block().stmt()])
        
        return [FuncDecl(name, params, retType, body)]
    
    def visitDatatype(self, ctx: MiniGoParser.DatatypeContext):
        if ctx.inttype():
            return IntType()
        elif ctx.booltype():
            return BoolType()
        elif ctx.stringtype():
            return StringType()
        elif ctx.floattype():
            return FloatType()
        elif ctx.arraytype():
            return ArrayType(self.visit(ctx.arraytype().multidimarray()))
        elif ctx.ID():
            return StructType(ctx.ID().getText())
        else:
            return VoidType()
        
    # def visitVardecl(self,ctx:MiniGoParser.VardeclContext):
    #     return VarDecl(ctx.ID().getText(),IntType(),None)
    
    
    def visitVardecl(self, ctx: MiniGoParser.VardeclContext):
        if ctx.vardecl_nor():
            var_nor = self.visit(ctx.vardecl_nor())
            print('var_nor', var_nor)
            return var_nor
        elif ctx.vardecl_array():
            var_array = self.visit(ctx.vardecl_array())
            print('var_array', var_array)
        else:
            var_obj = self.visit(ctx.vardecl_obj())
            print('var_obj', var_obj)
        
        return    
    
    def visitVardecl_nor(self, ctx: MiniGoParser.Vardecl_norContext):
        ids = self.visit(ctx.ids())
        datatype = self.visit(ctx.datatype())
        # expr = self.visit(ctx.expr())
        print('-------------------------------------')
        print(datatype)
        # print(expr)
        print('-------------------------------------')
        
        return list(map(lambda id : VarDecl(id, datatype, None), ids))
    
    def visitExpr(self, ctx: MiniGoParser.ExprContext):
        
        
        return
    
    def visitConstDecl(self, ctx: MiniGoParser.ConstdeclContext):
        
        return ConstDecl(ctx.conName().getText(), self.visit(ctx.conType()), self.visit(ctx.iniExpr()))

    def visitMethodDecl(self, ctx:MiniGoParser.MethoddeclContext):
        return

    def visitPrototype(self, ctx:MiniGoParser.PrototypeContext):
        return

    def visitIntType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitFloatType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitBoolType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitStringType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitVoidType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitArrayType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitStructType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitInterfaceType(self, ctx:MiniGoParser.DatatypeContext):
        return

    def visitBlock(self, ctx:MiniGoParser.BlockContext):
        return

    def visitAsign(self, ctx:MiniGoParser.StmtContext):
        return

    def visitIf(self, ctx:MiniGoParser.StmtContext):
        return

    def visitForBasic(self, ctx:MiniGoParser.StmtContext):
        return

    def visitForStep(self, ctx:MiniGoParser.StmtContext):
        return

    def visitForEach(self, ctx:MiniGoParser.StmtContext):
        return

    def visitContinue(self, ctx:MiniGoParser.StmtContext):
        return

    def visitBreak(self, ctx:MiniGoParser.StmtContext):
        return

    def visitReturn(self, ctx:MiniGoParser.StmtContext):
        return

    # def visitId(self, ctx:MiniGoParser.)

    # def visitArrayCell(self, ctx:MiniGoParser.)

    # def visitFieldAccess(self, ctx:MiniGoParser.)

    # def visitBinaryOp(self, ctx:MiniGoParser.)

    # def visitUnaryOp(self, ctx:MiniGoParser.)

    # def visitFuncCall(self, ctx:MiniGoParser.)

    # def visitMethCall(self, ctx:MiniGoParser.)

    # def visitIntLiteral(self, ctx:MiniGoParser.)

    # def visitFloatLiteral(self, ctx:MiniGoParser.)

    # def visitBooleanLiteral(self, ctx:MiniGoParser.)

    # def visitStringLiteral(self, ctx:MiniGoParser.)

    # def visitArrayLiteral(self, ctx:MiniGoParser.)

    # def visitStructLiteral(self, ctx:MiniGoParser.)

    # def visitNilLiteral(self, ctx:MiniGoParser.)

