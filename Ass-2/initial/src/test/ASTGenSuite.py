import unittest
from TestUtils import TestAST
from AST import *

class ASTGenSuite(unittest.TestCase):
# * ---------------------------------- Function test ----------------------------------
    def test_simple_program(self):
        """Simple program: int main() {} """
        input = """func main() {};"""
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,300))
        
    def test_simple_program2(self):
        """Simple program: int main() {} """
        input = """func main() int {};"""
        expect = str(Program([FuncDecl("main",[],IntType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,301))
        
    def test_simple_program3(self):
        """Simple program: int main() {} """
        input = """func main(x int, y float) {};"""
        expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('y',FloatType())],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,302))
        
    def test_simple_program4(self):
        """Simple program: int main() {} """
        input = """func main(x, z int, y, c float) {};"""
        expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,303))
        
    def test_simple_program5(self):
        """Simple program: int main() {} """
        input = """func main(x, z int, y, c float) float {};"""
        expect = str(Program([FuncDecl("main",[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,304))
    
    def test_simple_program6(self):
        """Simple program: int main() {} """
        input = """
        func main(x, z int, y, c float) float {}; 
        func main(x, z int, y, c float) float {};
        """
        expect = str(Program([FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([])),FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,305))
    
    def test_simple_program7(self):
        """Simple program: int main() {} """
        input = """
        func main(x, z int, y, c float) float {}; 
        func main() {};
        """
        expect = str(Program([FuncDecl('main',[ParamDecl('x',IntType()),ParamDecl('z',IntType()),ParamDecl('y',FloatType()),ParamDecl('c',FloatType())],FloatType(),Block([])),FuncDecl('main',[],VoidType(),Block([]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,306))

# * ---------------------------------- Function test ----------------------------------

# * ---------------------------------- Vardecl test ----------------------------------
    def test_more_complex_program(self):
        """More complex program"""
        input = """var x [5][y]int;"""
        expect = str(Program([VarDecl('x',ArrayType([IntLiteral(5),Id('y')],IntType()),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,307))
        
    def test_more_complex_program2(self):
        """More complex program"""
        input = """var x float;"""
        expect = str(Program([VarDecl('x',FloatType(),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,308))
        
    def test_more_complex_program3(self):
        """More complex program"""
        input = """var x float; var z [5]float = [5]float{1.,2.,3.,4.,5.};"""
        expect = str(Program([VarDecl('x',FloatType(),None),VarDecl('z',ArrayType([IntLiteral(5)],FloatType()),ArrayLiteral([IntLiteral(5)],FloatType(),[FloatLiteral('1.'),FloatLiteral('2.'),FloatLiteral('3.'),FloatLiteral('4.'),FloatLiteral('5.')]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,309))
        
    def test_more_complex_program4(self):
        """More complex program"""
        input = """var y float = 3.4; var t float = 1.;"""
        expect = str(Program([VarDecl('y',FloatType(),FloatLiteral('3.4')),VarDecl('t',FloatType(),FloatLiteral('1.'))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,310))
        
    def test_more_complex_program5(self):
        """More complex program"""
        input = """var x = 3.4; var z = 1.;"""
        expect = str(Program([VarDecl('x',None,FloatLiteral('3.4')),VarDecl('z',None,FloatLiteral('1.'))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,311))
    
    def test_call_without_parameter(self):
        """More complex program"""
        input = """func main () {}; var x int ;"""
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([])),VarDecl("x",IntType(),None)]))
        self.assertTrue(TestAST.checkASTGen(input,expect,312))
# * ---------------------------------- Vardecl test ----------------------------------
   
# * ---------------------------------- Constdecl test ----------------------------------
    def test_constdecl(self):
        """More complex program"""
        input = """const x int = 1;"""
        expect = str(Program([ConstDecl('x',IntType(),IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,313))
        
    def test_constdecl2(self):
        """More complex program"""
        input = """const x = 1;"""
        expect = str(Program([ConstDecl('x',None,IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,314))
        
    def test_constdecl3(self):
        """More complex program"""
        input = """const x = 1; const y float = 1.2;"""
        expect = str(Program([ConstDecl('x',None,IntLiteral(1)),ConstDecl('y',FloatType(),FloatLiteral(1.2))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,315))
        
    def test_constdecl4(self):
        """More complex program"""
        input = """func main () {}; const x int = 1 ;"""
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([])),ConstDecl('x',IntType(),IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,316))

    def test_constdecl5(self):
        """More complex program"""
        input = """var y = 2; const x int = 1 ;"""
        expect = str(Program([VarDecl('y',None,IntLiteral(2)),ConstDecl('x',IntType(),IntLiteral(1))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,317))
        
    def test_constdecl6(self):
        """More complex program"""
        input = """
        var y = 2 + 3; 
        const x int = 1 - 3;
        """
        expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),IntLiteral(3))),ConstDecl('x',IntType(),BinaryOp('-',IntLiteral(1),IntLiteral(3)))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,318))
    
    def test_constdecl7(self):
        """More complex program"""
        input = """
        var y = 2 + -3; 
        const x int = 1 - -3.7;
        const z float = -3.7;
        """
        expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),UnaryOp('-',IntLiteral(3)))),ConstDecl('x',IntType(),BinaryOp('-',IntLiteral(1),UnaryOp('-',FloatLiteral(3.7)))),ConstDecl('z',FloatType(),UnaryOp('-',FloatLiteral(3.7)))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,319))
        
    def test_constdecl8(self):
        """More complex program"""
        input = """
        var y = 2 + 3; 
        const x [5][5]int = [5][5]int{
            {1,1,1,1,1},
            {2,2,2,2,2},
            {3,3,3,3,3},
            {4,4,4,4,4},
            {5,5,5,5,5}};
        """
        expect = str(Program([VarDecl('y',None,BinaryOp('+',IntLiteral(2),IntLiteral(3))),ConstDecl('x',ArrayType([IntLiteral(5),IntLiteral(5)],IntType()),ArrayLiteral([IntLiteral(5),IntLiteral(5)],IntType(),[[IntLiteral(1),IntLiteral(1),IntLiteral(1),IntLiteral(1),IntLiteral(1)],[IntLiteral(2),IntLiteral(2),IntLiteral(2),IntLiteral(2),IntLiteral(2)],[IntLiteral(3),IntLiteral(3),IntLiteral(3),IntLiteral(3),IntLiteral(3)],[IntLiteral(4),IntLiteral(4),IntLiteral(4),IntLiteral(4),IntLiteral(4)],[IntLiteral(5),IntLiteral(5),IntLiteral(5),IntLiteral(5),IntLiteral(5)]]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,320))

# * ---------------------------------- Constdecl test ----------------------------------

# * ---------------------------------- MethodDecl test ----------------------------------

    def test_methodDecl(self):
        """More complex program"""
        input = """
        func (c Calculator) Add(x int) int {
        }
        func (d Dog) Hunt(x string) {
        }
        """
        expect = str(Program([MethodDecl('c',Id('Calculator'),FuncDecl('Add',[ParamDecl('x',IntType())],IntType(),Block([]))),MethodDecl('d',Id('Dog'),FuncDecl('Hunt',[ParamDecl('x',StringType())],VoidType(),Block([])))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,321))

# * ---------------------------------- MethodDecl test ----------------------------------

# * ---------------------------------- Interface test ----------------------------------

    def test_interface(self):
        """More complex program"""
        input = """
        type Calculator interface {
            Add(x, y int) int;
            Subtract(a, b float, c int) float;
            Reset();
            SayHello(name string);
        }
        """
        expect = str(Program([InterfaceType('Calculator',[Prototype('Add',[IntType(),IntType()],IntType()),Prototype('Subtract',[FloatType(),FloatType(),IntType()],FloatType()),Prototype('Reset',[],VoidType()),Prototype('SayHello',[StringType()],VoidType())])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,322))

# * ---------------------------------- Interface test ----------------------------------

# * ---------------------------------- Assignment test ----------------------------------
    def test_assignment(self):
        """More complex program"""
        input = """
        func main() {
            person[2].name := "John";
            a[3][2] := b[5] + 5 + 3;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(FieldAccess(ArrayCell(Id('person'),[IntLiteral(2)]),'name'),StringLiteral("\"John\"")),Assign(ArrayCell(Id('a'),[IntLiteral(3),IntLiteral(2)]),BinaryOp('+',BinaryOp('+',ArrayCell(Id('b'),[IntLiteral(5)]),IntLiteral(5)),IntLiteral(3)))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,323))
        
    def test_assignment2(self):
        """More complex program"""
        input = """
        func main() {
            a := 0b1010;
            var x float = 1.;
            var y float = 1.3e3;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('a'),IntLiteral('0b1010')),VarDecl('x',FloatType(),FloatLiteral('1.')),VarDecl('y',FloatType(),FloatLiteral('1.3e3'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,324))
        
    def test_assignment3(self):
        """More complex program"""
        input = """
        func main() {
            a := 0o0234;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('a'),IntLiteral('0o0234'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,325)) 
# * ---------------------------------- Assignment test ----------------------------------

# * ---------------------------------- Struct test ----------------------------------

    def test_struct(self):
        """More complex program"""
        input = """
        func main() {
            var x person = person{ name: "John", age: 20 };
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,326)) 

# * ---------------------------------- Struct test ----------------------------------

# * ---------------------------------- For test ----------------------------------

    def test_for(self):
        """More complex program"""
        input = """
        func main() {
            for i < 10 {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForBasic(BinaryOp('<',Id('i'),IntLiteral('10')),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,327)) 
        
    def test_for2(self):
        """More complex program"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForStep(Assign(Id('i'),IntLiteral('0')),BinaryOp('<',Id('i'),IntLiteral('10')),Assign(Id('i'),BinaryOp('+',Id('i'),IntLiteral(1))),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,328)) 

    def test_for3(self):
        """More complex program"""
        input = """
        func main() {
            for var i int = 0; i < 10; i += 1 {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForStep(VarDecl('i',IntType(),IntLiteral('0')),BinaryOp('<',Id('i'),IntLiteral('10')),Assign(Id('i'),BinaryOp('+',Id('i'),IntLiteral('1'))),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,329)) 
        
    def test_for4(self):
        """More complex program"""
        input = """
        func main() {
            arr := [3]int{10, 20, 30}
            for index, value := range arr {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('arr'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')])),ForEach(Id('index'),Id('value'),Id('arr'),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,330)) 
        
    def test_for5(self):
        """More complex program"""
        input = """
        func main() {
            for index, value := range [3]int{10, 20, 30} {
                var x person = person{ name: "John", age: 20 };
                y := 5;
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForEach(Id('index'),Id('value'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')]),Block([VarDecl('x',Id('person'),StructLiteral('person',[('name',StringLiteral("\"John\"")),('age',IntLiteral('20'))])),Assign(Id('y'),IntLiteral('5'))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,331)) 
        
    def test_for6(self):
        """More complex program"""
        input = """
        func main() {
            arr := [3]int{10, 20, 30}
            for _, value := range arr {
            
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('arr'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')])),ForEach(Id('_'),Id('value'),Id('arr'),Block([]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,332)) 
    
# * ---------------------------------- For test ----------------------------------

# * ---------------------------------- Break/Continue test ----------------------------------

    def test_break_continue(self):
        """More complex program"""
        input = """
        func main() {
            break;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Break()]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,333))
        
    def test_break_continue2(self):
        """More complex program"""
        input = """
        func main() {
            continue;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Continue()]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,334))

# * ---------------------------------- Break/Continue test ----------------------------------

# * ---------------------------------- Return test ----------------------------------

    def test_return(self):
        """More complex program"""
        input = """
        func main() {
            return 0;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(IntLiteral('0'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,335))
        
    def test_return2(self):
        """More complex program"""
        input = """
        func main() {
            return 3 + 4;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(BinaryOp('+',IntLiteral('3'),IntLiteral('4')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,336))
        
    def test_return3(self):
        """More complex program"""
        input = """
        func main() {
            arr := [3]int{10, 20, 30};
            return arr;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('arr'),ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')])),Return(Id('arr'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,337))
        
    def test_return4(self):
        """More complex program"""
        input = """
        func main() {
            return [3]int{10, 20, 30};
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(ArrayLiteral([IntLiteral('3')],IntType(),[IntLiteral('10'),IntLiteral('20'),IntLiteral('30')]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,338))
        
    def test_return5(self):
        """More complex program"""
        input = """
        func main() {
            return -10;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Return(UnaryOp('-',IntLiteral('10')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,339))

# * ---------------------------------- Return test ----------------------------------

# * ---------------------------------- FuncCall test ----------------------------------

    def test_funcCall(self):
        """More complex program"""
        input = """
        
        func main() {
            test("Hello", "World");
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([FuncCall('test',[StringLiteral("\"Hello\""),StringLiteral("\"World\"")])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,340))
        
    def test_funcCall2(self):
        """More complex program"""
        input = """
        
        func main() {
            add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([FuncCall('add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,341))
        
    def test_funcCall3(self):
        """More complex program"""
        input = """
        func add(a int, b int) int {
            return a + b;
        }
        
        func main() {
            var x = add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('add',[ParamDecl('a',IntType()),ParamDecl('b',IntType())],IntType(),Block([Return(BinaryOp('+',Id('a'),Id('b')))])),FuncDecl('main',[],VoidType(),Block([VarDecl('x',None,FuncCall('add',[IntLiteral('3'),IntLiteral('4')]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,342))

# * ---------------------------------- FuncCall test ----------------------------------

# * ---------------------------------- MethodCall test ----------------------------------

    def test_methodCall(self):
        """More complex program"""
        input = """
        func main() {
            calculator.add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([MethCall(Id('calculator'),'add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,343))
        
    def test_methodCall2(self):
        """More complex program"""
        input = """
        func main() {
            a[3].add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([MethCall(ArrayCell(Id('a'),[IntLiteral('3')]),'add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,344))
        
    def test_methodCall3(self):
        """More complex program"""
        input = """
        func main() {
            test("hello").add(3, 4)
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([MethCall(FuncCall('test',[StringLiteral("\"hello\"")]),'add',[IntLiteral('3'),IntLiteral('4')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,345))

# * ---------------------------------- MethodCall test ----------------------------------

# * ---------------------------------- FieldAccess test ----------------------------------

    def test_fieldAccess(self):
        """More complex program"""
        input = """
        func main() {
            person.name := "John";
            person.age := 30;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(FieldAccess(Id('person'),'name'),StringLiteral("\"John\"")),Assign(FieldAccess(Id('person'),'age'),IntLiteral('30'))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,346))

# * ---------------------------------- FieldAccess test ----------------------------------

# * ---------------------------------- StructType test ----------------------------------

    def test_structType(self):
        """More complex program"""
        input = """
         type Person struct {
            name string ;
            age int ;
            isStudent boolean;
            gpa float;
            arr [10]int;
            arr2 [10][10]int;
        }
        """
        expect = str(Program([StructType('Person',[('name',StringType()),('age',IntType()),('isStudent',BoolType()),('gpa',FloatType()),('arr',ArrayType([IntLiteral('10')],IntType())),('arr2',ArrayType([IntLiteral('10'),IntLiteral('10')],IntType()))],[])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,347))

# * ---------------------------------- StructType test ----------------------------------

# * ---------------------------------- ifStmt test ----------------------------------

    def test_ifStmt(self):
        """More complex program"""
        input = """
        func main() {
            if (x > 10) {
                println("x is greater than 10");
            } else if (x == 10) {
                println("x is equal to 10");
            } else {
                println("x is less than 10");
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([If(BinaryOp('>',Id('x'),IntLiteral('10')),Block([FuncCall('println',[StringLiteral("\"x is greater than 10\"")])]),If(BinaryOp('==',Id('x'),IntLiteral('10')),Block([FuncCall('println',[StringLiteral("\"x is equal to 10\"")])]),Block([FuncCall('println',[StringLiteral("\"x is less than 10\"")])])))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,348))

# * ---------------------------------- ifStmt test ----------------------------------

# * ---------------------------------- Random test ----------------------------------

    def test_complex_function(self):
        """Function with return statement"""
        input = """func add(a int, b int) int { return a + b; }"""
        expect = str(Program([FuncDecl("add",[ParamDecl("a",IntType()), ParamDecl("b",IntType())],IntType(),Block([Return(BinaryOp("+", Id("a"), Id("b")))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,349))
    
    def test_nested_if(self):
        """Nested if statements"""
        input = """
        func main() {
            if (x > 10) {
                if (x < 20) {
                    println("x is between 10 and 20");
                }
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([If(BinaryOp(">", Id("x"), IntLiteral(10)),Block([If(BinaryOp("<", Id("x"), IntLiteral(20)),Block([FuncCall("println",[StringLiteral("\"x is between 10 and 20\"")])]),None)]),None)]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,350))
    
    def test_for_loop(self):
        """For loop with initialization and condition"""
        input = """
        func main() {
            for i := 0; i < 5; i *= 1 {
                println(i);
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([ForStep(Assign(Id('i'),IntLiteral('0')),BinaryOp('<',Id('i'),IntLiteral('5')),Assign(Id('i'),BinaryOp('*',Id('i'),IntLiteral('1'))),Block([FuncCall('println',[Id('i')])]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,351))
    
    def test_while_loop(self):
        """While loop with condition"""
        input = """
        func main() {
            for x < 100 {
                x := x * 2;
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([ForBasic(BinaryOp("<", Id("x"), IntLiteral('100')), Block([Assign(Id("x"), BinaryOp("*", Id("x"), IntLiteral('2')))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,352))
    
    def test_struct_declaration(self):
        """Struct declaration"""
        input = """
        type Person struct {
            name string;
            age int;
        }
        """
        expect = str(Program([StructType("Person", [("name", StringType()), ("age", IntType())], [])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,353))
    
    def test_method_call(self):
        """Calling a method on a struct"""
        input = """
        func main() {
            p.sayHello();
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([MethCall(Id("p"), "sayHello", [])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,354))
    
    def test_array_access(self):
        """Accessing an array element"""
        input = """
        func main() {
            x := arr[5];
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([Assign(Id("x"), ArrayCell(Id("arr"), [IntLiteral(5)]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,355))
    
    def test_large_testcase(self):
        """Complex function with multiple statements"""
        input = """
        func main() {
            var x int = 5;
            var y float = 2.5;
            if (x > 3) {
                y := y * 2;
            } else {
                y := y + 1;
            }
            println(y);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            VarDecl("x", IntType(), IntLiteral('5')),
            VarDecl("y", FloatType(), FloatLiteral('2.5')),
            If(BinaryOp(">", Id("x"), IntLiteral('3')), Block([Assign(Id("y"), BinaryOp("*", Id("y"), IntLiteral('2')))]), Block([Assign(Id("y"), BinaryOp("+", Id("y"), IntLiteral('1')))])),
            FuncCall("println", [Id("y")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,356))
        
    def test_recursive_function(self):
        """Recursive function"""
        input = """
        func factorial(n int) int {
            if (n == 0) {
                return 1;
            }
            return n * factorial(n - 1);
        }
        """
        expect = str(Program([FuncDecl("factorial",[ParamDecl("n", IntType())],IntType(),Block([
            If(BinaryOp("==", Id("n"), IntLiteral('0')),Block([Return(IntLiteral('1'))]),None),
            Return(BinaryOp("*", Id("n"), FuncCall("factorial",[BinaryOp("-", Id("n"), IntLiteral('1'))])))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,357))
        
    def test_function_with_multiple_returns(self):
        """Function with multiple return statements"""
        input = """
        func check(x int) int {
            if (x < 0) {
                return -1;
            }
            if (x == 0) {
                return 0;
            }
            return 1;
        }
        """
        expect = str(Program([FuncDecl("check",[ParamDecl("x", IntType())],IntType(),Block([
            If(BinaryOp("<", Id("x"), IntLiteral('0')),Block([Return(UnaryOp("-", IntLiteral('1')))]),None),
            If(BinaryOp("==", Id("x"), IntLiteral('0')),Block([Return(IntLiteral('0'))]),None),
            Return(IntLiteral('1'))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,358))
        
    def test_nested_loops(self):
        """Nested loops"""
        input = """
        func main() {
            for i := 0; i < 5; i += 1 {
                for j := 0; j < 5; j += 1 {
                    println(i, j);
                }
            }
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([
            ForStep(Assign(Id('i'),IntLiteral('0')),BinaryOp('<',Id('i'),IntLiteral('5')),Assign(Id('i'),BinaryOp('+',Id('i'),IntLiteral('1'))),
                Block([ForStep(Assign(Id('j'),IntLiteral('0')),BinaryOp('<',Id('j'),IntLiteral('5')),Assign(Id('j'),BinaryOp('+',Id('j'),IntLiteral('1'))),
                        Block([FuncCall('println',[Id('i'),Id('j')])]))]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,359))

    def test_struct_with_methods(self):
        """Struct with methods"""
        input = """
        type Person struct {
            name string;
            age int;
           
        }
        """
        expect = str(Program([StructType("Person",[("name",StringType()), ("age",IntType())],
            [])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,360))

    def test_complex_function_call(self):
        """Function call with complex expressions as arguments"""
        input = """
        func main() {
            result := compute(10 + 2, arr[3] * 5, person.getAge());
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("result"),FuncCall("compute",[
                BinaryOp("+", IntLiteral('10'), IntLiteral('2')),
                BinaryOp("*", ArrayCell(Id("arr"), [IntLiteral('3')]), IntLiteral('5')),
                MethCall(Id("person"),"getAge",[])
            ]))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,361))

    def test_struct_array_assignment(self):
        """Assign values to struct fields and array elements"""
        input = """
        func main() {
            person.name := "Alice";
            matrix[1][2] := 42;
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(FieldAccess(Id("person"),"name"),StringLiteral("\"Alice\"")),
            Assign(ArrayCell(Id("matrix"), [IntLiteral('1'), IntLiteral('2')]), IntLiteral('42'))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,362))
        
    def test_logical_bitwise_operations(self):
        """Logical and bitwise operations"""
        input = """
        func main() {
            var x boolean = a && b || !c;
            var y int = a[3] + person.getAge() * 9;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([
            VarDecl('x',BoolType(),BinaryOp('||',BinaryOp('&&',Id('a'),Id('b')),UnaryOp('!',Id('c')))),
            VarDecl('y',IntType(),BinaryOp('+',ArrayCell(Id('a'),[IntLiteral('3')]),BinaryOp('*',MethCall(Id('person'),'getAge',[]),IntLiteral('9'))))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,363))

    def test_multi_dimensional_arrays(self):
        """Multi-dimensional array access"""
        input = """
        func main() {
            var x int = arr[3][2][1];
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([VarDecl('x',
                                                                           IntType(),
                                                                           ArrayCell(
                                                                               ArrayCell(
                                                                                   ArrayCell(Id('arr'),
                                                                                             [IntLiteral('3')]),[IntLiteral('2')]),[IntLiteral('1')]))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,364))

    def test_function_returning_struct(self):
        """Function returning a struct"""
        input = """
        func createPerson(name string, age int) Person {
            return Person{name: name, age: age};
        }
        """
        expect = str(Program([FuncDecl("createPerson",[ParamDecl("name",StringType()), ParamDecl("age",IntType())],Id("Person"),Block([
            Return(StructLiteral("Person",[("name",Id("name")), ("age",Id("age"))]))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,365))

    def test_function_returning_array(self):
        """Function returning an array"""
        input = """
        func generateArray(size int) [size]int {
            return [size]int{1, 2, 3, 4, 5};
        }
        """
        expect = str(Program([FuncDecl("generateArray",[ParamDecl("size",IntType())],ArrayType([Id("size")],IntType()),Block([
            Return(ArrayLiteral([Id("size")],IntType(),[IntLiteral('1'),IntLiteral('2'),IntLiteral('3'),IntLiteral('4'),IntLiteral('5')]))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,366))
    
    def test_fixed_array(self):
        """Fixed array with primitive types"""
        input = """
        func main() {
            var numbers [5]int;
            numbers[0] := 10;
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            VarDecl("numbers",ArrayType([IntLiteral('5')],IntType()),None),
            Assign(ArrayCell(Id("numbers"),[IntLiteral('0')]),IntLiteral('10'))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,367))
    
    def test_nested_structs(self):
        """Struct containing another struct"""
        input = """
        type Address struct {
            city string;
            zip int;
        }
        type Person struct {
            name string;
            age int;
            address Address;
        }
        """
        expect = str(Program([
            StructType("Address",[("city",StringType()), ("zip",IntType())],[]),
            StructType("Person",[("name",StringType()), ("age",IntType()), ("address",Id("Address"))],[])
        ]))
        self.assertTrue(TestAST.checkASTGen(input,expect,368))

    def test_interface_with_methods(self):
        """Interface with multiple methods"""
        input = """
        type Animal interface {
            Speak() string;
            Move(speed int);
        }
        """
        expect = str(Program([InterfaceType("Animal",[
            Prototype("Speak",[],StringType()),
            Prototype("Move",[IntType()],VoidType())
        ])]))
        self.assertTrue(TestAST.checkASTGen(input,expect,369))

    def test_function_overloading(self):
        """Function overloading with different parameter lists"""
        input = """
        func print(value int) { println(value); }
        func print(value string) { println(value); }
        """
        expect = str(Program([
            FuncDecl("print",[ParamDecl("value",IntType())],VoidType(),Block([
                FuncCall("println",[Id("value")])
            ])),
            FuncDecl("print",[ParamDecl("value",StringType())],VoidType(),Block([
                FuncCall("println",[Id("value")])
            ]))
        ]))
        self.assertTrue(TestAST.checkASTGen(input,expect,370))

    def test_typedef_integer(self):
            """Type definition for integer alias"""
            input = """
                var Day int;
            """
            expect = str(Program([
                VarDecl("Day",IntType(),None)
            ]))
            self.assertTrue(TestAST.checkASTGen(input,expect,371))

    def test_nested_function_calls(self):
        """Nested function calls"""
        input = """
        func main() {
            result := max(min(10, 20), abs(-5));
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("result"),FuncCall("max",[
                FuncCall("min",[IntLiteral('10'), IntLiteral('20')]),
                FuncCall("abs",[UnaryOp("-", IntLiteral('5'))])
            ]))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,372))

    def test_function_with_default_values(self):
        """Function with default parameter values"""
        input = """
        func greet(name string, greeting string) {
            println(greeting, name);
        }
        """
        expect = str(Program([FuncDecl("greet",[
            ParamDecl("name",StringType()), 
            ParamDecl("greeting",StringType())
        ],VoidType(),Block([
            FuncCall("println",[Id("greeting"), Id("name")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,373))

    def test_anonymous_function(self):
        """Anonymous function (lambda)"""
        input = """
        func main() {
            square := sqr(2);
            println(square);
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([
            Assign(Id('square'),FuncCall('sqr',[IntLiteral('2')])),
            FuncCall('println',[Id('square')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,374))

    def test_struct_inside_function(self):
        """Declare and use struct inside a function"""
        input = """
        func main() {
            type Point struct { x int; y int; }
            p := Point{x: 10, y: 20};
            println(p.x, p.y);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            StructType("Point",[("x",IntType()), ("y",IntType())],[]),
            Assign(Id("p"),StructLiteral("Point",[("x",IntLiteral('10')), ("y",IntLiteral('20'))])),
            FuncCall("println",[FieldAccess(Id("p"),"x"), FieldAccess(Id("p"),"y")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,375))
        
    def test_multi_level_struct_access(self):
        """Accessing fields in nested structs"""
        input = """
        func main() {
            type Address struct { city string; zip int; }
            type Person struct { name string; address Address; }
            p := Person{name: "Alice", address: Address{city: "NY", zip: 10001}};
            println((p.address).city);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            StructType("Address",[("city",StringType()), ("zip",IntType())],[]),
            StructType("Person",[("name",StringType()), ("address",Id("Address"))],[]),
            Assign(Id("p"),StructLiteral("Person",[
                ("name",StringLiteral("\"Alice\"")), 
                ("address",StructLiteral("Address",[
                    ("city",StringLiteral("\"NY\"")), 
                    ("zip",IntLiteral(10001))
                ]))
            ])),
            FuncCall("println",[FieldAccess(FieldAccess(Id("p"),"address"),"city")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,376))

    def test_function_with_multiple_returns2(self):
        """Function returning multiple values"""
        input = """
        func divide(a int, b int) int {
            return a / b % b;
        }
        """
        expect = str(Program([
            FuncDecl('divide',[ParamDecl('a',IntType()),ParamDecl('b',IntType())],IntType(),Block([
                Return(BinaryOp('%',BinaryOp('/',Id('a'),Id('b')),Id('b')))
            ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,377))


    def test_function_passing_function(self):
        """Function accepting another function as a parameter"""
        input = """
        func apply(y int, x int) int {
            print( x + y * x)
            print( (x + y) * x)
            
        }
        """
        expect = str(Program([
            FuncDecl('apply',[
                ParamDecl('y',IntType()),ParamDecl('x',IntType())],
                IntType(),
                Block([
                    FuncCall('print',[BinaryOp('+',Id('x'),BinaryOp('*',Id('y'),Id('x')))]),
                    FuncCall('print',[BinaryOp('*',BinaryOp('+',Id('x'),Id('y')),Id('x'))])
                ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,378))
        
    
    def test_array_of_structs(self):
        """Array of struct elements"""
        input = """
        func main() {
            var people [3]Person = [3]Person{
                Person{name: "Alice", age: 25},
                Person{name: "Bob", age: 30},
                Person{name: "Charlie", age: 35}
            };
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            VarDecl("people",ArrayType([IntLiteral(3)],Id("Person")),
                ArrayLiteral([IntLiteral(3)],Id("Person"),[
                    StructLiteral("Person",[("name",StringLiteral("\"Alice\"")), ("age",IntLiteral(25))]),
                    StructLiteral("Person",[("name",StringLiteral("\"Bob\"")), ("age",IntLiteral(30))]),
                    StructLiteral("Person",[("name",StringLiteral("\"Charlie\"")), ("age",IntLiteral(35))])
                ])
            )
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,379))
        
    def test_function_multiple_return(self):
        """Function returning multiple values"""
        input = """
        func swap(a int, b int) int {
            return b - a;
        }
        """
        expect = str(Program([FuncDecl('swap',[ParamDecl('a',IntType()),ParamDecl('b',IntType())],IntType(),Block([Return(BinaryOp('-',Id('b'),Id('a')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,380))
        
    def test_break_in_loop(self):
        """Using break in a loop"""
        input = """
        func main() {
            for i := 0; i < 10; i := i + 1 {
                if (i == 5) {
                    break;
                }
                putIntLn(i);
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            ForStep(Assign(Id("i"),IntLiteral('0')),BinaryOp("<", Id("i"), IntLiteral('10')),Assign(Id("i"),BinaryOp("+", Id("i"), IntLiteral('1'))),
                Block([
                    If(BinaryOp("==", Id("i"), IntLiteral('5')), Block([Break()]),None),
                    FuncCall("putIntLn",[Id("i")])
                ])
            )])
        )]))
        self.assertTrue(TestAST.checkASTGen(input,expect,381))

    def test_nested_loops_continue(self):
        """Nested loops with continue"""
        input = """
        func main() {
            for i := 0; i < 3; i := i + 1 {
                for j := 0; j < 3; j := j + 1 {
                    if (j == 1) {
                        continue;
                    }
                    putIntLn(i * 10 + j);
                }
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            ForStep(Assign(Id("i"),IntLiteral('0')),BinaryOp("<", Id("i"), IntLiteral('3')),Assign(Id("i"),BinaryOp("+", Id("i"), IntLiteral('1'))),
                Block([
                    ForStep(Assign(Id("j"),IntLiteral('0')),BinaryOp("<", Id("j"), IntLiteral('3')),Assign(Id("j"),BinaryOp("+", Id("j"), IntLiteral('1'))),
                        Block([
                            If(BinaryOp("==", Id("j"), IntLiteral('1')), Block([Continue()]),None),
                            FuncCall("putIntLn",[BinaryOp("+", BinaryOp("*", Id("i"), IntLiteral('10')), Id("j"))])
                        ])
                    )
                ])
            )])
        )]))
        self.assertTrue(TestAST.checkASTGen(input,expect,382))

    def test_function_returning_boolean(self):
        """Function returning a boolean expression"""
        input = """
        func isEven(n int) boolean {
            return n % 2 == 0;
        }
        """
        expect = str(Program([FuncDecl("isEven",[ParamDecl("n", IntType())], BoolType(), Block([
            Return(BinaryOp("==", BinaryOp("%", Id("n"), IntLiteral('2')), IntLiteral('0')))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,383))

    def test_boolean_operators_in_if(self):
        """Using boolean operators in if condition"""
        input = """
        func main() {
            if (a > 5 && b < 10 || c == 0) {
                putStringLn("Condition met");
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            If(BinaryOp("||", BinaryOp("&&", BinaryOp(">", Id("a"), IntLiteral('5')), BinaryOp("<", Id("b"), IntLiteral('10'))), BinaryOp("==", Id("c"), IntLiteral('0'))),
                Block([
                    FuncCall("putStringLn",[StringLiteral("\"Condition met\"")])
                ]),
                None
            )])
        )]))
        self.assertTrue(TestAST.checkASTGen(input,expect,384))

    def test_mutual_recursion(self):
        """Mutual recursion between two functions"""
        input = """
        func isEven(n int) boolean {
            if (n == 0) {
                return true;
            }
            return isOdd(n - 1);
        }

        func isOdd(n int) boolean {
            if (n == 0) {
                return false;
            }
            return isEven(n - 1);
        }
        """
        expect = str(Program([
            FuncDecl("isEven",[ParamDecl("n", IntType())], BoolType(), Block([
                If(BinaryOp("==", Id("n"), IntLiteral('0')), Block([Return(BooleanLiteral('true'))]),None),
                Return(FuncCall("isOdd", [BinaryOp("-", Id("n"), IntLiteral('1'))]))
            ])),
            FuncDecl("isOdd",[ParamDecl("n", IntType())], BoolType(), Block([
                If(BinaryOp("==", Id("n"), IntLiteral('0')), Block([Return(BooleanLiteral('false'))]),None),
                Return(FuncCall("isEven", [BinaryOp("-", Id("n"), IntLiteral('1'))]))
            ]))
        ]))
        self.assertTrue(TestAST.checkASTGen(input,expect,385))
        
    def test_factorial_with_loop(self):
        """Computing factorial using a for loop"""
        input = """
        func factorial(n int) int {
            result := 1;
            for i := 2; i <= n; i := i + 1 {
                result := result * i;
            }
            return result;
        }
        """
        expect = str(Program([FuncDecl("factorial",[ParamDecl("n", IntType())], IntType(), Block([
            Assign(Id("result"), IntLiteral('1')),
            ForStep(Assign(Id("i"), IntLiteral('2')), BinaryOp("<=", Id("i"), Id("n")), Assign(Id("i"), BinaryOp("+", Id("i"), IntLiteral('1'))),
                Block([
                    Assign(Id("result"), BinaryOp("*", Id("result"), Id("i")))
                ])
            ),
            Return(Id("result"))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,386))


        
    def test_builtin_functions(self):
        """Using built-in functions"""
        input = """
        func main() {
            x := getInt();
            putIntLn(x);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("x"), FuncCall("getInt",[])),
            FuncCall("putIntLn", [Id("x")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,387))
        
    def test_float_arithmetic_operations(self):
        """Performing arithmetic operations on floats"""
        input = """
        func main() {
            x := 5.5;
            y := x * 2.0 + 3.3;
            putFloatLn(y);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("x"), FloatLiteral('5.5')),
            Assign(Id("y"), BinaryOp("+", BinaryOp("*", Id("x"), FloatLiteral('2.0')), FloatLiteral('3.3'))),
            FuncCall("putFloatLn", [Id("y")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,388))


    def test_string_operations(self):
        """Performing string concatenation"""
        input = """
        func main() {
            greeting := "Hello, " + "MiniGo!";
            putStringLn(greeting);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("greeting"), BinaryOp("+", StringLiteral("\"Hello, \""), StringLiteral("\"MiniGo!\""))),
            FuncCall("putStringLn", [Id("greeting")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,389))

    def test_boolean_expressions(self):
        """Using boolean expressions"""
        input = """
        func main() {
            x := true && false || !true;
            putBoolLn(x);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("x"), BinaryOp("||", BinaryOp("&&", BooleanLiteral('true'), BooleanLiteral('false')), UnaryOp("!", BooleanLiteral('true')))),
            FuncCall("putBoolLn", [Id("x")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,390))

    def test_multi_dimensional_array_access(self):
        """Accessing elements in a multi-dimensional array"""
        input = """
        func main() {
            arr := [2][3]int{{1, 2, 3}, {4, 5, 6}};
            x := arr[1][2];
            putIntLn(x);
        }
        """
        expect = str(Program([
            FuncDecl('main',[],VoidType(),Block([
                Assign(Id('arr'),
                       ArrayLiteral([IntLiteral(2),IntLiteral(3)],
                                    IntType(),[
                                        [IntLiteral(1),IntLiteral(2),IntLiteral(3)],
                                        [IntLiteral(4),IntLiteral(5),IntLiteral(6)]
                                    ])),
                Assign(Id('x'),
                       ArrayCell(ArrayCell(Id('arr'),[IntLiteral('1')]),[IntLiteral('2')])),
                FuncCall('putIntLn',[Id('x')])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,391))

    def test_struct_with_methods2(self):
        """Defining and using struct methods"""
        input = """
        type Person struct {
            name string;
        }
        func (p Person) Greet() string {
            return "Hello, " + p.name;
        }
        func main() {
            p := Person{name: "Alice"};
            putStringLn(p.Greet());
        }
        """
        expect = str(Program([
            StructType('Person',[('name',StringType())],[]),
            MethodDecl('p',
                       Id('Person'),
                       FuncDecl('Greet',[],
                                StringType(),
                                Block([
                                    Return(BinaryOp('+',StringLiteral("\"Hello, \""),FieldAccess(Id('p'),'name')))]
                                      ))),
            FuncDecl('main',
                     [],
                     VoidType(),
                     Block([
                         Assign(Id('p'),
                                StructLiteral('Person',
                                              [('name',StringLiteral("\"Alice\""))])),
                         FuncCall('putStringLn',[MethCall(Id('p'),'Greet',[])])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,392))
        
    def test_nil_with_interfaces(self):
        """Assigning nil to an interface"""
        input = """
        func main() {
            var obj = nil;
            putBoolLn(obj == nil);
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([VarDecl('obj',None,NilLiteral()),FuncCall('putBoolLn',[BinaryOp('==',Id('obj'),NilLiteral())])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,393))

    def test_continue_in_loops(self):
        """Using continue in a for loop"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                if (i % 2 == 0) {
                    continue;
                }
                putIntLn(i);
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            ForStep(Assign(Id("i"),IntLiteral('0')),BinaryOp("<", Id("i"), IntLiteral('10')),Assign(Id("i"),BinaryOp("+", Id("i"), IntLiteral('1'))),
                Block([
                    If(BinaryOp("==", BinaryOp("%", Id("i"), IntLiteral('2')), IntLiteral('0')), Block([Continue()]),None),
                    FuncCall("putIntLn",[Id("i")])
                ])
            )])
        )]))
        self.assertTrue(TestAST.checkASTGen(input,expect,394))

    def test_variable_shadowing(self):
        """Variable shadowing in nested scopes"""
        input = """
        func main() {
            x := 10;
            {
                x := 20;
                putIntLn(x);
            }
            putIntLn(x);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Assign(Id("x"), IntLiteral('10')),
            Block([
                Assign(Id("x"), IntLiteral('20')),
                FuncCall("putIntLn", [Id("x")])
            ]),
            FuncCall("putIntLn", [Id("x")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,395))
        
    def test_deeply_nested_blocks(self):
        """Testing deeply nested blocks"""
        input = """
        func main() {
            {
                {
                    {
                        {
                            x := 100;
                            putIntLn(x);
                        }
                    }
                }
            }
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            Block([
                Block([
                    Block([
                        Block([
                            Assign(Id("x"), IntLiteral('100')),
                            FuncCall("putIntLn", [Id("x")])
                        ])
                    ])
                ])
            ])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,396))


    def test_recursive_function2(self):
        """Recursive function call"""
        input = """
        func factorial(n int) int {
            if (n == 0) {
                return 1;
            }
            return n * factorial(n - 1);
        }
        """
        expect = str(Program([FuncDecl("factorial",[ParamDecl("n", IntType())], IntType(), Block([
            If(BinaryOp("==", Id("n"), IntLiteral(0)), Block([Return(IntLiteral(1))]),None),
            Return(BinaryOp("*", Id("n"), FuncCall("factorial", [BinaryOp("-", Id("n"), IntLiteral(1))])))
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,397))
        
    def test_large_function(self):
        """Large function with multiple statements"""
        input = """
        func process() {
            a := 5;
            b := 10;
            c := a + b;
            d := c * 2;
            putIntLn(d);
        }
        """
        expect = str(Program([FuncDecl("process",[],VoidType(),Block([
            Assign(Id("a"), IntLiteral('5')),
            Assign(Id("b"), IntLiteral('10')),
            Assign(Id("c"), BinaryOp("+", Id("a"), Id("b"))),
            Assign(Id("d"), BinaryOp("*", Id("c"), IntLiteral('2'))),
            FuncCall("putIntLn", [Id("d")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,398))

    def test_invalid_operations(self):
        """Checking how invalid operations are handled"""
        input = """
        func main() {
            x := "Hello" - 5;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),Block([Assign(Id('x'),BinaryOp('-',StringLiteral("\"Hello\""),IntLiteral('5')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,399))

    def test_uninitialized_variable(self):
        """Using an uninitialized variable"""
        input = """
        func main() {
            var x int;
            putIntLn(x);
        }
        """
        expect = str(Program([FuncDecl("main",[],VoidType(),Block([
            VarDecl("x", IntType(), None),
            FuncCall("putIntLn", [Id("x")])
        ]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,400))

    def test_complex_program(self):
        """Complex MiniGo program combining multiple features"""
        input = """
        func main() {
            var a int = 10;
            var b float = 2.5;
            if (a > 5) {
                for i := 0; i < a; i += 1 {
                    if (i % 2 == 0) {
                        continue;
                    }
                    putIntLn(i);
                }
            }
            result := factorial(a);
            putIntLn(result);
        }
        
        func factorial(n int) int {
            if (n == 0) {
                return 1;
            }
            return n * factorial(n - 1);
        }
        """
        expect = str(Program([
            FuncDecl("main",[],VoidType(),Block([
                VarDecl("a", IntType(), IntLiteral('10')),
                VarDecl("b", FloatType(), FloatLiteral('2.5')),
                If(BinaryOp(">", Id("a"), IntLiteral('5')), Block([
                    ForStep(Assign(Id("i"),IntLiteral('0')),BinaryOp("<", Id("i"), Id("a")),Assign(Id("i"),BinaryOp("+", Id("i"), IntLiteral('1'))),
                        Block([
                            If(BinaryOp("==", BinaryOp("%", Id("i"), IntLiteral('2')), IntLiteral('0')), Block([Continue()]),None),
                            FuncCall("putIntLn",[Id("i")])
                        ])
                    )
                ]),None),
                Assign(Id("result"), FuncCall("factorial", [Id("a")])),
                FuncCall("putIntLn", [Id("result")])
            ])),
            FuncDecl("factorial",[ParamDecl("n", IntType())], IntType(), Block([
                If(BinaryOp("==", Id("n"), IntLiteral('0')), Block([Return(IntLiteral('1'))]),None),
                Return(BinaryOp("*", Id("n"), FuncCall("factorial", [BinaryOp("-", Id("n"), IntLiteral('1'))])))
            ]))
        ]))
        self.assertTrue(TestAST.checkASTGen(input,expect,401))
        
    def test_complex_program1(self):
        """Complex MiniGo program combining multiple features"""
        input = """

        type Student struct {
            id int;
            name string;
            score float;
        }
        func main() {
            var students [3]Student = [3]Student{
                Student{id: 1, name: "Tom", score: 85.5},
                Student{id: 2, name: "Jerry", score: 92.0},
                Student{id: 3, name: "Spike", score: 78.0}};
            var total float = 0.0;
            for i := 0; i < 3; i += 1 {
                total := total + students[i].score;
                putStringLn(students[i].name);
                putIntLn(students[i].id);
                putFloatLn(students[i].score);
            }
            var avg float = total / 3.0;
            putFloatLn(avg);
            if (avg >= 80.0) {
                putStringLn("Good Class");
            } else {
                putStringLn("Needs Improvement");
            }
            putLn();
        };
        """
        expect = str(Program([
            StructType('Student',
                       [('id',IntType()),('name',StringType()),('score',FloatType())],
                       []),
            FuncDecl('main',[],VoidType(),
                     Block([
                         VarDecl('students',
                                 ArrayType([IntLiteral('3')],
                                           Id('Student')),
                                 ArrayLiteral([IntLiteral('3')],
                                              Id('Student'),
                                              [
                                                  StructLiteral('Student',
                                                                [('id',IntLiteral('1')),
                                                                 ('name',StringLiteral("\"Tom\"")),
                                                                 ('score',FloatLiteral('85.5'))]),
                                                  StructLiteral('Student',
                                                                [('id',IntLiteral('2')),
                                                                 ('name',StringLiteral("\"Jerry\"")),
                                                                 ('score',FloatLiteral('92.0'))]),
                                                  StructLiteral('Student',
                                                                [('id',IntLiteral('3')),
                                                                 ('name',StringLiteral("\"Spike\"")),
                                                                 ('score',FloatLiteral('78.0'))])])),
                         VarDecl('total',FloatType(),FloatLiteral('0.0')),
                         ForStep(
                             Assign(Id('i'),IntLiteral('0')),
                             BinaryOp('<',Id('i'),IntLiteral(3)),
                             Assign(Id('i'),BinaryOp('+',Id('i'),IntLiteral('1'))),
                             Block([
                                 Assign(Id('total'),BinaryOp('+',Id('total'),FieldAccess(ArrayCell(Id('students'),[Id('i')]),'score'))),
                                 FuncCall('putStringLn',[FieldAccess(ArrayCell(Id('students'),[Id('i')]),'name')]),
                                 FuncCall('putIntLn',[FieldAccess(ArrayCell(Id('students'),[Id('i')]),'id')]),
                                 FuncCall('putFloatLn',[FieldAccess(ArrayCell(Id('students'),[Id('i')]),'score')])])),
                         VarDecl('avg',FloatType(),BinaryOp('/',Id('total'),FloatLiteral('3.0'))),
                         FuncCall('putFloatLn',[Id('avg')]),If(BinaryOp('>=',Id('avg'),FloatLiteral('80.0')),
                                                               Block([FuncCall('putStringLn',[StringLiteral("\"Good Class\"")])]),
                                                               Block([FuncCall('putStringLn',[StringLiteral("\"Needs Improvement\"")])])),
                         FuncCall('putLn',[])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,402))
        
    def test_complex_program2(self):
        """Complex MiniGo program combining multiple features"""
        input = """
        type Calculator interface {
            Add(x int, y int) int;
            Subtract(x int, y int) int;
        }
        type SimpleCalc struct {
            base int;
        }
        func (sc SimpleCalc) Add(x int, y int) int {
            return x + y + sc.base;
        }
        func (sc SimpleCalc) Subtract(x int, y int) int {
            return x - y + sc.base;
        }
        func main() {
            var calc Calculator = SimpleCalc{base: 10};
            var sum int = calc.Add(5, 3);
            putIntLn(sum);
            var diff int = calc.Subtract(15, 4);
            putIntLn(diff);
            if (sum > diff) {
                putStringLn("Sum is greater");
            } else {
                putStringLn("Diff is greater");
            }
            var results [2]int = [2]int{sum, diff};
            for i := 0; i < 2; i += 1 {
                putIntLn(results[i]);
            }
            putLn();
        };
        """
        expect = str(Program([
            InterfaceType('Calculator',
                          [Prototype('Add',[IntType(),IntType()],IntType()),
                           Prototype('Subtract',[IntType(),IntType()],IntType())]),
            StructType('SimpleCalc',[('base',IntType())],[]),
            MethodDecl('sc',Id('SimpleCalc'),
                       FuncDecl('Add',
                                [ParamDecl('x',IntType()),
                                 ParamDecl('y',IntType())],
                                IntType(),
                                Block([
                                    Return(BinaryOp('+',BinaryOp('+',Id('x'),Id('y')),FieldAccess(Id('sc'),'base')))]))),
            MethodDecl('sc',Id('SimpleCalc'),
                       FuncDecl('Subtract',
                                [ParamDecl('x',IntType()),
                                 ParamDecl('y',IntType())],
                                IntType(),
                                Block([Return(BinaryOp('+',BinaryOp('-',Id('x'),Id('y')),FieldAccess(Id('sc'),'base')))]))),
            FuncDecl('main',[],VoidType(),
                     Block([
                         VarDecl('calc',
                                 Id('Calculator'),
                                 StructLiteral('SimpleCalc',[('base',IntLiteral('10'))])),
                         VarDecl('sum',
                                 IntType(),
                                 MethCall(Id('calc'),'Add',[IntLiteral('5'),IntLiteral('3')])),
                         FuncCall('putIntLn',[Id('sum')]),
                         VarDecl('diff',
                                 IntType(),
                                 MethCall(Id('calc'),'Subtract',
                                            [IntLiteral('15'),IntLiteral('4')])),
                         FuncCall('putIntLn',[Id('diff')]),If(BinaryOp('>',Id('sum'),Id('diff')),
                                                              Block([FuncCall('putStringLn',[StringLiteral("\"Sum is greater\"")])]),
                                                              Block([FuncCall('putStringLn',[StringLiteral("\"Diff is greater\"")])])),
                         VarDecl('results',ArrayType([IntLiteral('2')],IntType()),ArrayLiteral([IntLiteral('2')],IntType(),[Id('sum'),Id('diff')])),
                         ForStep(Assign(Id('i'),IntLiteral('0')),
                             BinaryOp('<',Id('i'),IntLiteral('2')),
                             Assign(Id('i'),BinaryOp('+',Id('i'),IntLiteral('1'))),
                             Block([FuncCall('putIntLn',[ArrayCell(Id('results'),[Id('i')])])])),
                         FuncCall('putLn',[])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,403))

    def test_complex_program3(self):
        """Complex MiniGo program combining multiple features"""
        input = """
        const SIZE = 10;
        var globalFib [SIZE]int;
        func fib(n int) int {
            if (n <= 1) {
                return n;
            }
            return fib(n - 1) + fib(n - 2);
        }
        type FibHolder struct {
            nums [SIZE]int;
        }
        func (f FibHolder) Sum() int {
            var s int = 0;
            for i := 0; i < SIZE; i += 1 {
                s += f.nums[i];
            }
            return s;
        }
        func main() {
            for i := 0; i < SIZE; i += 1 {
                globalFib[i] := fib(i);
            }
            var holder FibHolder = FibHolder{nums: globalFib};
            var total int = holder.Sum();
            putIntLn(total);
            for i, v := range globalFib {
                putIntLn(v);
            }
            if (total > 50) {
                putStringLn("Fibonacci High");
            } else {
                putStringLn("Fibonacci Low");
            }
            var avg float = total / SIZE;
            putFloatLn(avg);
            var flag boolean = (globalFib[SIZE-1] > globalFib[SIZE-2]);
            if (flag) {
                putStringLn("Increasing");
            } else {
                putStringLn("Not Increasing");
            }
            putLn();
        };
        """
        expect = str(Program([ConstDecl('SIZE',None,IntLiteral('10')),
                              VarDecl('globalFib',ArrayType([Id('SIZE')],IntType()),None),
                              FuncDecl('fib',
                                       [ParamDecl('n',IntType())],
                                       IntType(),
                                       Block([If(BinaryOp('<=',Id('n'),IntLiteral('1')),
                                                 Block([Return(Id('n'))]),
                                                 None),
                                              Return(BinaryOp(
                                                  '+',
                                                  FuncCall('fib',[
                                                      BinaryOp('-',Id('n'),IntLiteral('1'))]),
                                                  FuncCall('fib',[
                                                      BinaryOp('-',Id('n'),IntLiteral('2'))])))])),
                              StructType('FibHolder',[('nums',ArrayType([Id('SIZE')],IntType()))],[]),
                              MethodDecl('f',Id('FibHolder'),
                                         FuncDecl('Sum',
                                                  [],
                                                  IntType(),
                                                  Block([
                                                      VarDecl('s',IntType(),IntLiteral('0')),
                                                      ForStep(Assign(Id('i'),IntLiteral('0')),
                                                              BinaryOp('<',Id('i'),Id('SIZE')),
                                                              Assign(Id('i'),
                                                                     BinaryOp(
                                                                         '+',
                                                                         Id('i'),
                                                                         IntLiteral('1'))),
                                                              Block([
                                                                  Assign(Id('s'),
                                                                         BinaryOp(
                                                                             '+',
                                                                             Id('s'),
                                                                             ArrayCell(FieldAccess(Id('f'),'nums'),[Id('i')])))])),
                                                      Return(Id('s'))]))),
                              FuncDecl('main',[],VoidType(),Block([
                                  ForStep(Assign(Id('i'),
                                                 IntLiteral('0')),
                                          BinaryOp(
                                              '<',
                                              Id('i'),
                                              Id('SIZE')),
                                          Assign(Id('i'),BinaryOp(
                                              '+',
                                              Id('i'),
                                              IntLiteral('1'))),
                                          Block([
                                              Assign(ArrayCell(Id('globalFib'),[Id('i')]),
                                                     FuncCall('fib',[Id('i')]))])),
                                  VarDecl('holder',
                                          Id('FibHolder'),
                                          StructLiteral('FibHolder',
                                                        [('nums',Id('globalFib'))])),
                                  VarDecl('total',
                                          IntType(),
                                          MethCall(Id('holder'),'Sum',[])),
                                  FuncCall('putIntLn',[Id('total')]),
                                  ForEach(Id('i'),
                                          Id('v'),
                                          Id('globalFib'),
                                          Block([
                                              FuncCall('putIntLn',[Id('v')])])),
                                  If(BinaryOp(
                                      '>',
                                      Id('total'),
                                      IntLiteral('50')),
                                     Block([FuncCall('putStringLn',
                                                     [StringLiteral("\"Fibonacci High\"")])]),
                                     Block([FuncCall('putStringLn',
                                                     [StringLiteral("\"Fibonacci Low\"")])])),
                                  VarDecl('avg',
                                          FloatType(),
                                          BinaryOp(
                                              '/',
                                              Id('total'),
                                              Id('SIZE'))),
                                  FuncCall('putFloatLn',[Id('avg')]),
                                  VarDecl('flag',
                                          BoolType(),
                                          BinaryOp(
                                              '>',
                                              ArrayCell(
                                                  Id('globalFib'),
                                                  [BinaryOp(
                                                      '-',
                                                      Id('SIZE'),
                                                      IntLiteral('1'))]),
                                              ArrayCell(
                                                  Id('globalFib'),
                                                  [BinaryOp(
                                                      '-',
                                                      Id('SIZE'),
                                                      IntLiteral('2'))]))),
                                  If(Id('flag'),
                                     Block([
                                         FuncCall('putStringLn',[StringLiteral("\"Increasing\"")])]),
                                     Block([
                                         FuncCall('putStringLn',[StringLiteral("\"Not Increasing\"")])])),
                                  FuncCall('putLn',[])]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,404))

    def test_uninitialized_variable2(self):
        """Using an uninitialized variable"""
        input = """
        func main() {
            var x = a + b + c + d;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),
                                       Block([
                                           VarDecl('x',
                                                   None,
                                                   BinaryOp(
                                                       '+',
                                                       BinaryOp(
                                                           '+',
                                                           BinaryOp(
                                                               '+',
                                                               Id('a'),
                                                               Id('b')),
                                                           Id('c')),
                                                       Id('d')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,405))
        
    def test_uninitialized_variable3(self):
        """Using an uninitialized variable"""
        input = """
        func main() {
            var x = a[3].base + b.base + !c + d;
        }
        """
        expect = str(Program([FuncDecl('main',[],VoidType(),
                                       Block([VarDecl('x',
                                                      None,
                                                      BinaryOp(
                                                          '+',
                                                          BinaryOp(
                                                              '+',
                                                              BinaryOp(
                                                                  '+',
                                                                  FieldAccess(
                                                                      ArrayCell(Id('a'),[IntLiteral('3')]),
                                                                      'base'),
                                                                  FieldAccess(
                                                                      Id('b'),
                                                                      'base')),
                                                              UnaryOp('!',Id('c'))),
                                                          Id('d')))]))]))
        self.assertTrue(TestAST.checkASTGen(input,expect,406))

# * ---------------------------------- Random test ----------------------------------