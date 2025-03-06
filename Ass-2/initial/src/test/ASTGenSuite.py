import unittest
from TestUtils import TestAST
from AST import *

class ASTGenSuite(unittest.TestCase):
# # * ---------------------------------- Function test ----------------------------------
#     def test_simple_program(self):
#         """Simple program: int main() {} """
#         input = """func main() {};"""
#         expect = str(Program([FuncDecl("main",[],VoidType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,300))
        
#     def test_simple_program2(self):
#         """Simple program: int main() {} """
#         input = """func main() int {};"""
#         expect = str(Program([FuncDecl("main",[],IntType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,301))
        
#     def test_simple_program3(self):
#         """Simple program: int main() {} """
#         input = """func main(x int, y float) {};"""
#         expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('y',FloatType())],VoidType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,302))
        
#     def test_simple_program4(self):
#         """Simple program: int main() {} """
#         input = """func main(x, z int, y, c float) {};"""
#         expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],VoidType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,303))
        
#     def test_simple_program5(self):
#         """Simple program: int main() {} """
#         input = """func main(x, z int, y, c float) float {};"""
#         expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,304))
    
#     def test_simple_program6(self):
#         """Simple program: int main() {} """
#         input = """
#         func main(x, z int, y, c float) float {}; 
#         func main(x, z int, y, c float) float {};
#         """
#         expect = str(Program([FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([])),FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,305))
    
#     def test_simple_program7(self):
#         """Simple program: int main() {} """
#         input = """
#         func main(x, z int, y, c float) float {}; 
#         func main() {};
#         """
#         expect = str(Program([FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([])),FuncDecl('main',[],VoidType(),Block([]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,306))

# # * ---------------------------------- Function test ----------------------------------

# # * ---------------------------------- Vardecl test ----------------------------------
#     def test_more_complex_program(self):
#         """More complex program"""
#         input = """var x [5][y]int;"""
#         expect = str(Program([VarDecl('x',ArrayType([IntLiteral(5),Id('y')],IntType()),None)]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,307))
        
#     def test_more_complex_program2(self):
#         """More complex program"""
#         input = """var x float;"""
#         expect = str(Program([VarDecl('x',FloatType(),None)]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,308))
        
#     def test_more_complex_program3(self):
#         """More complex program"""
#         input = """var x float; var z [5]float = [5]float{1.,2.,3.,4.,5.};"""
#         expect = str(Program([VarDecl('x',FloatType(),None),VarDecl('z',ArrayType([IntLiteral(5)],FloatType()),ArrayLiteral([IntLiteral(5)],FloatType(),[FloatLiteral(1.0),FloatLiteral(2.0),FloatLiteral(3.0),FloatLiteral(4.0),FloatLiteral(5.0)]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,309))
        
#     def test_more_complex_program4(self):
#         """More complex program"""
#         input = """var y float = 3.4; var t float = 1.;"""
#         expect = str(Program([VarDecl('y',FloatType(),FloatLiteral(3.4)),VarDecl('t',FloatType(),FloatLiteral(1.0))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,310))
        
#     def test_more_complex_program5(self):
#         """More complex program"""
#         input = """var x = 3.4; var z = 1.;"""
#         expect = str(Program([VarDecl('x',None,FloatLiteral(3.4)),VarDecl('z',None,FloatLiteral(1.0))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,311))
    
#     def test_call_without_parameter(self):
#         """More complex program"""
#         input = """func main () {}; var x int ;"""
#         expect = str(Program([FuncDecl("main",[],VoidType(),Block([])),VarDecl("x",IntType(),None)]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,312))
# # * ---------------------------------- Vardecl test ----------------------------------
   
# # * ---------------------------------- Constdecl test ----------------------------------
#     def test_constdecl(self):
#         """More complex program"""
#         input = """const x int = 1;"""
#         expect = str(Program([ConstDecl('x',IntType(),IntLiteral(1))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,313))
        
#     def test_constdecl2(self):
#         """More complex program"""
#         input = """const x = 1;"""
#         expect = str(Program([ConstDecl('x',None,IntLiteral(1))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,314))
        
#     def test_constdecl3(self):
#         """More complex program"""
#         input = """const x = 1; const y float = 1.2;"""
#         expect = str(Program([ConstDecl('x',None,IntLiteral(1)),ConstDecl('y',FloatType(),FloatLiteral(1.2))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,315))
        
#     def test_constdecl4(self):
#         """More complex program"""
#         input = """func main () {}; const x int = 1 ;"""
#         expect = str(Program([FuncDecl('main',[],VoidType(),Block([])),ConstDecl('x',IntType(),IntLiteral(1))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,316))

#     def test_constdecl5(self):
#         """More complex program"""
#         input = """var y = 2; const x int = 1 ;"""
#         expect = str(Program([VarDecl('y',None,IntLiteral(2)),ConstDecl('x',IntType(),IntLiteral(1))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,317))
        
#     def test_constdecl5(self):
#         """More complex program"""
#         input = """
#         var y = 2 + 3; 
#         const x int = 1 - 3;
#         """
#         expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),IntLiteral(3))),ConstDecl('x',IntType(),BinaryOp('-',IntLiteral(1),IntLiteral(3)))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,318))
    
#     def test_constdecl6(self):
#         """More complex program"""
#         input = """
#         var y = 2 + -3; 
#         const x int = 1 - -3.7;
#         const z float = -3.7;
#         """
#         expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),UnaryOp('-',IntLiteral(3)))),ConstDecl('x',IntType(),BinaryOp('-',IntLiteral(1),UnaryOp('-',FloatLiteral(3.7)))),ConstDecl('z',FloatType(),UnaryOp('-',FloatLiteral(3.7)))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,319))
        
#     def test_constdecl7(self):
#         """More complex program"""
#         input = """
#         var y = 2 + 3; 
#         const x [5][5]int = [5][5]int{
#             {1,1,1,1,1},
#             {2,2,2,2,2},
#             {3,3,3,3,3},
#             {4,4,4,4,4},
#             {5,5,5,5,5}};
#         """
#         expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),IntLiteral(3))),ConstDecl('x',ArrayType([IntLiteral(5),IntLiteral(5)],IntType()),ArrayLiteral([IntLiteral(5),IntLiteral(5)],IntType(),[[IntLiteral(1),IntLiteral(1),IntLiteral(1),IntLiteral(1),IntLiteral(1)],[IntLiteral(2),IntLiteral(2),IntLiteral(2),IntLiteral(2),IntLiteral(2)],[IntLiteral(3),IntLiteral(3),IntLiteral(3),IntLiteral(3),IntLiteral(3)],[IntLiteral(4),IntLiteral(4),IntLiteral(4),IntLiteral(4),IntLiteral(4)],[IntLiteral(5),IntLiteral(5),IntLiteral(5),IntLiteral(5),IntLiteral(5)]]))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,320))

# # * ---------------------------------- Constdecl test ----------------------------------

# # * ---------------------------------- MethodDecl test ----------------------------------

#     def test_methodDecl(self):
#         """More complex program"""
#         input = """
#         func (c Calculator) Add(x int) int {
#         }
#         func (d Dog) Hunt(x string) {
#         }
#         """
#         expect = str(Program([MethodDecl('c','Calculator',FuncDecl('Add',[ParamDecl('x',IntType())],IntType(),Block([]))),MethodDecl('d','Dog',FuncDecl('Hunt',[ParamDecl('x',StringType())],VoidType(),Block([])))]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,321))

# # * ---------------------------------- MethodDecl test ----------------------------------

# # * ---------------------------------- Interface test ----------------------------------

#     def test_interface(self):
#         """More complex program"""
#         input = """
#         type Calculator interface {
#             Add(x, y int) int;
#             Subtract(a, b float, c int) float;
#             Reset();
#             SayHello(name string);
#         }
#         """
#         expect = str(Program([InterfaceType('Calculator',[Prototype('Add',[IntType(),IntType()],IntType()),Prototype('Subtract',[FloatType(),FloatType(),IntType()],FloatType()),Prototype('Reset',[],VoidType()),Prototype('SayHello',[StringType()],VoidType())])]))
#         self.assertTrue(TestAST.checkASTGen(input,expect,321))

# * ---------------------------------- Interface test ----------------------------------

# * ---------------------------------- Assignment test ----------------------------------
    def test_interface(self):
        """More complex program"""
        input = """
        func main() {
            person[2].name := "John";
            a[3][2] := 5 + 3;
        }
        """
        expect = str(Program([InterfaceType('Calculator',[Prototype('Add',[IntType(),IntType()],IntType()),Prototype('Subtract',[FloatType(),FloatType(),IntType()],FloatType()),Prototype('Reset',[],VoidType()),Prototype('SayHello',[StringType()],VoidType())])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,322))
# * ---------------------------------- Assignment test ----------------------------------
