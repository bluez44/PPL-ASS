import unittest
from TestUtils import TestParser

class ParserSuite(unittest.TestCase):
    def test_simple_program(self):
        """Simple program: void main() {} """
        input = """func main() {};"""
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect,201))

    def test_more_complex_program(self):
        """More complex program"""
        input = """func foo () {
        };"""
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect,202))
    
    def test_wrong_miss_close(self):
        """Miss ) void main( {}"""
        input = """func main({};"""
        expect = "Error on line 1 col 11: {"
        self.assertTrue(TestParser.checkParser(input, expect,203))
        
    def test_wrong_variable(self):
        input = """var int;"""
        expect = "Error on line 1 col 5: int"
        self.assertTrue(TestParser.checkParser(input, expect,204))
        
    def test_wrong_index(self):
        input = """var i ;"""
        expect = "Error on line 1 col 7: ;"
        self.assertTrue(TestParser.checkParser(input, expect,205))
        
    def test_assignment(self):
        input = """
        /* This is a block 
            /*
            This is another block
            */ 
        */
        ////This is a line comment
        var a string = "Hello";
        func main() {
            a := "Hello World";
            b := 1 + 2;
        };"""
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect, 206))
        
    def test_assignment_wrong(self):
        input = """
        var nums = [4]int{1, 2, 3, 4}
        func main(x, y int, a string) { // x, y are parameters
            nums[0] := 5
            nums[1] := 6
            nums[2] := 7
            nums[3] := 8
            nums[4] := 9
            arr := [5]int{1,2,3,4,5}
        }
        """
        expect = "successful"
        self.assertTrue(TestParser.checkParser(input, expect, 207))
        
    def test_vardecl_1(self):
        input = """
        var x boolean = true;
        var y boolean = false;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 208))
        
    def test_vardecl_2(self):
        input = """
        var x int = 0;
        var y int = 2;
        var z int = 0x1;
        var t int = 0o1;
        var u int = 0b1;
        var a int = 0B1;
        var b int = 0O1;
        var c int = 0X1;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 209))
        
    def test_vardecl_3(self):
        input = """
        var x float = 0.0;
        var y float = 1.0e2;
        var z float = 1.0e-2;
        var t float = 1.0E-2;
        var u float = 1.0e+2;
        var a float = 1.0E+2;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 210))
        
    def test_vardecl_4(self):
        input = """
        var x string = "Hello";
        var y string = "Hello\\n World";
        var z string = "Hello\\t World";
        var t string = "Hello\\\\ World";
        var u string = "Hello\\" World";
        var a string = "Hello\\r World";
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 211))
        
    def test_vardecl_5(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        var p Person = Person{name: "John", age: 20};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 212))
        
    def test_vardecl_6(self):
        input = """
        var x = [5]int{1,2,3,4,5};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 213))
        
    def test_vardecl_7(self):
        input = """
        var x = [5]int{1,2,3,4,5};
        var y = [5][5]int{{1,2,3,4,5}, {6,7,8,9,10}, {11,12,13,14,15}, {16,17,18,19,20}, {21,22,23,24,25}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 214))
        
    def test_vardecl_8(self):
        input = """
        type Person struct {
            name string;
            age int;
        };
        
        var p = [2]Person{Person{name: "John", age: 20}, Person{name: "Alice", age: 25}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 215))
        
    def test_vardecl_9(self):
        input = """
        var x = [5]string{"Hello", "World", "Goodbye", "Vietnam", "Hanoi"};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 216))
        
    def test_vardecl_10(self):
        input = """
        var x = [5]float{1.0, 2.0, 3.0, 4.0, 5.0};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 217))
        
    def test_vardecl_11(self):
        input = """
        var x = [5]bool{true, false, true, false, true};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 218))
        
    def test_vardecl_12(self):
        input = """
        type Person struct {
            height float;
            weight float;
        };
        
        var p = [2]Person{Person{height: 1.7, weight: 60.0}, Person{height: 1.6, weight: 50.0}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 219))
        
    def test_vardecl_13(self):
        input = """
        type Person struct {
            phoneNumber [2]string; 
            name string;
        };
        
        var p = [2]Person{Person{phoneNumber: [2]string{"0123456789", "0987654321"}, name: "John"}, Person{phoneNumber: [2]string{"0123456789", "0987654321"}, name: "Alice"}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 220))
    
    def test_vardecl_14(self):
        """test array of booleans"""
        input = """
        var flags = [3]bool{true, false, true};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 221))

    def test_function_no_return(self):
        """test function without return value"""
        input = """
        func printMessage() {
            fmt.Println("Hello, MiniGo!");
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 222))

    def test_function_with_return(self):
        """test function with return value"""
        input = """
        func square(x int) int {
            return x * x;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 223))

    def test_function_with_multiple_params(self):
        """test function with multiple parameters"""
        input = """
        func add(x int, y int) int {
            return x + y;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 224))

    def test_function_call(self):
        """test function call"""
        input = """
        func main() {
            result := add(3, 5);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 225))

    def test_if_statement(self):
        """test if statement"""
        input = """
        func main() {
            if x > 10 {
                y := x - 5;
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 226))

    def test_if_else_statement(self):
        """test if-else statement"""
        input = """
        func main() {
            if x > 10 {
                y := x - 5;
            } else {
                y := x + 5;
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 227))

    def test_nested_if_statement(self):
        """test nested if statements"""
        input = """
        func main() {
            if x > 10 {
                if y < 5 {
                    z := x - y;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 228))

    def test_for_loop(self):
        """test for loop"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                fmt.Println(i);
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 229))

    def test_while_like_loop(self):
        """test for loop behaving like while"""
        input = """
        func main() {
            for x > 0 {
                x -= 1;
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 230))

    def test_break_continue(self):
        """test break and continue"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                if i == 5 {
                    break;
                };
                if i % 2 == 0 {
                    continue;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 231))

    def test_return_statement(self):
        """test return statement"""
        input = """
        func getValue() int {
            return 42;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 232))

    def test_return_void_function(self):
        """test return in void function"""
        input = """
        func doNothing() {
            return;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 233))

    def test_array_indexing(self):
        """test array indexing"""
        input = """
        arr := [3]int{10, 20, 30}
        p := Person{name: "Alice", age: 30}
        q := Person{}
        marr := [2][3]int{{1, 2, 3}, {4, 5, 6}}
        add(3, 4);
        reset()
        foo(2 + x, 4 / y); m.goo();
        func main() {
            arr := [5]int{1,2,3,4,5};
            x := arr[2];
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 234))

    def test_struct_with_methods(self):
        """test struct with methods"""
        input = """
        type Rectangle struct {
            width int;
            height int;
        };

        func (r Rectangle) Area() int {
            return r.width * r.height;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 235))

    def test_interface(self):
        """test interface definition"""
        input = """
        type Shape interface {
            getArea() float;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 236))

    def test_struct_implementation(self):
        """test struct implementing an interface"""
        input = """
        type Circle struct {
            radius float;
        };

        func (c Circle) getArea() float {
            return 3.14 * c.radius * c.radius;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 237))

    def test_function_with_struct_return(self):
        """test function returning a struct"""
        input = """
        func getRectangle() Rectangle {
            return Rectangle{width: 10, height: 5};
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 238))

    def test_complex_expression(self):
        """test complex arithmetic expression"""
        input = """
        func main() {
            result := (a + b) * (c - d) / e;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 239))

    def test_function_call_with_array(self):
        """test function call with array"""
        input = """
        func sum(arr [5]int) int {
            total := 0;
            for i := 0; i < 5; i += 1 {
                total += arr[i];
            };
            return total;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 240))
        
    def test_array_initialization(self):
        """test array initialization"""
        input = """
        var numbers = [3]int{1, 2, 3};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 241))

    def test_nested_struct(self):
        """test nested struct"""
        input = """
        type Address struct {
            city string;
            zip int;
        };

        type Person struct {
            name string;
            address Address;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 242))

    def test_struct_array(self):
        """test struct containing an array"""
        input = """
        type School struct {
            students [10]string;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 243))

    def test_assignment_with_expression(self):
        """test assignment using expressions"""
        input = """
        func main() {
            a := (b + c) * d / e;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 244))

    def test_boolean_expressions(self):
        """test boolean expressions"""
        input = """
        func main() {
            result := (a && b) || (!c);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 245))

    def test_function_returning_array(self):
        """test function returning an array"""
        input = """
        func getValues() [5]int {
            return [5]{1, 2, 3, 4, 5};
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 246))

    def test_empty_struct(self):
        """test empty struct"""
        input = """
        type Empty struct {};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 247))

    def test_invalid_function_declaration(self):
        """test function declaration missing parentheses"""
        input = """
        func invalidFunc {
            return 0;
        };
        """
        expected = "Error on line 2 col 26: {"
        self.assertTrue(TestParser.checkParser(input, expected, 248))

    def test_function_call_with_expression(self):
        """test function call with an expression"""
        input = """
        func main() {
            result := add(3 * 4, 5 + 2);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 249))

    def test_string_with_escape_sequences(self):
        """test string with escape sequences"""
        input = """
        var message string = "Hello\\nWorld\\tTabbed\\rCarriage";
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 250))

    def test_struct_with_method(self):
        """test struct with method"""
        input = """
        type Circle struct {
            radius float;
        };

        func (c Circle) getArea() float {
            return 3.14 * c.radius * c.radius;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 251))

    def test_invalid_array_syntax(self):
        """test invalid array declaration"""
        input = """
        var arr = [5 int{1, 2, 3, 4, 5};
        """
        expected = "Error on line 2 col 22: int"
        self.assertTrue(TestParser.checkParser(input, expected, 252))

    def test_complex_for_loop(self):
        """test complex for loop"""
        input = """
        func main() {
            for i := 0; i < 100; i += 10 {
                fmt.Println(i);
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 253))

    def test_multiple_return_values(self):
        """test function returning multiple values"""
        input = """
        func getCoordinates() (int, int) {
            return 10, 20;
        };
        """
        expected = "Error on line 2 col 31: ("
        self.assertTrue(TestParser.checkParser(input, expected, 254))

    def test_nested_loops(self):
        """test nested loops"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                for j := 0; j < 5; j += 1 {
                    fmt.Println(i, j);
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 255))

    def test_interface_with_method(self):
        """test interface with a method"""
        input = """
        type Shape interface {
            getArea() float;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 256))

    def test_break_in_loop(self):
        """test break inside loop"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                if i == 5 {
                    break;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 257))

    def test_continue_in_loop(self):
        """test continue inside loop"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                if i % 2 == 0 {
                    continue;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 258))

    def test_struct_with_array_field_1(self):
        """test struct containing an array"""
        input = """
        type Student struct {
            grades [5]int;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 259))

    def test_function_with_default_return(self):
        """test function returning default value"""
        input = """
        func getZero() int {
            return 0;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 260))

    def test_invalid_return_type_1(self):
        """test function with invalid return type"""
        input = """
        func invalid() string int {
            return "Hello";
        };
        """
        expected = "Error on line 2 col 31: int"
        self.assertTrue(TestParser.checkParser(input, expected, 261))

    def test_array_with_function_call(self):
        """test array initialized with function call"""
        input = """
        var numbers = [3]int{getValue(), getValue(), getValue()};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 262))

    # ? HOW TO KNOW DOES BREAK STATEMENT OUTSIDE LOOP
    def test_invalid_break_outside_loop(self):
        """test break statement outside loop"""
        input = """
        func main() {
            break;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 263))
        
    def test_continue_outside_loop(self):
        """test continue statement outside loop"""
        input = """
        func main() {
            continue;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 264))

    def test_multiple_variable_declaration(self):
        """test multiple variable declarations"""
        input = """
        var x, y, z int = 1, 2, 3;
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 265))

    def test_nested_function_calls(self):
        """test nested function calls"""
        input = """
        func main() {
            result := add(2, multiply(3, 4));
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 266))

    def test_array_indexing_in_expression(self):
        """test array indexing in expressions"""
        input = """
        var x = 3;
        x := 2;
        func main() {
            x := arr[2] + arr[3] * 5;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 267))

    def test_struct_with_boolean_field(self):
        """test struct containing boolean field"""
        input = """
        type Status struct {
            active bool;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 268))

    def test_for_loop_with_break(self):
        """test for loop with break"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                if i == 5 {
                    break;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 269))

    def test_invalid_array_declaration(self):
        """test invalid array declaration"""
        input = """
        var arr = [5]int{1, 2, 3, 4, 5;
        """
        expected = "Error on line 2 col 39: ;"
        self.assertTrue(TestParser.checkParser(input, expected, 270))

    def test_nested_loops_with_continue(self):
        """test nested loops with continue"""
        input = """
        func main() {
            for i := 0; i < 10; i += 1 {
                for j := 0; j < 5; j += 1 {
                    if j == 2 {
                        continue;
                    };
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 271))

    def test_function_with_default_arguments(self):
        """test function with default arguments"""
        input = """
        func greet(name string = "Guest") {
            fmt.Println("Hello, " + name);
        };
        """
        expected = "Error on line 2 col 32: ="
        self.assertTrue(TestParser.checkParser(input, expected, 272))

    def test_empty_function_body(self):
        """test function with empty body"""
        input = """
        func doNothing() {};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 273))

    def test_interface_with_multiple_methods(self):
        """test interface with multiple methods"""
        input = """
        type Shape interface {
            getArea() float;
            getPerimeter() float;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 274))

    def test_struct_with_method_call(self):
        """test struct method call"""
        input = """
        func main() {
            r := Rectangle{width: 10, height: 5};
            area := r.getArea();
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 275))

    def test_invalid_return_type_2(self):
        """test function with invalid return type"""
        input = """
        func invalid() int float {
            return 42;
        };
        """
        expected = "Error on line 2 col 28: float"
        self.assertTrue(TestParser.checkParser(input, expected, 276))

    # ? Cái nào mới đúng vậy trời
    def test_empty_array_initialization(self):
        """test empty array initialization"""
        input = """
        var arr = [5]int{};
        """
        expected = "Error on line 2 col 26: }"
        self.assertTrue(TestParser.checkParser(input, expected, 277))

    def test_boolean_comparison_expression(self):
        """test boolean comparison"""
        input = """
        func main() {
            result := a > b && c < d;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 278))

    def test_struct_with_nested_array(self):
        """test struct with nested array"""
        input = """
        type Matrix struct {
            values [3][3]int;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 279))

    def test_invalid_struct_initialization(self):
        """test invalid struct initialization"""
        input = """
        var p = Person{name "John", age: 20};
        """
        expected = "Error on line 2 col 29: \"John\""
        self.assertTrue(TestParser.checkParser(input, expected, 280))

    def test_function_with_expression_in_return(self):
        """test function returning an expression"""
        input = """
        func calculate() int {
            return (a + b) * c;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 281))

    def test_struct_with_array_field_2(self):
        """test struct containing an array"""
        input = """
        type Student struct {
            grades [5]int;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 282))

    def test_function_returning_struct(self):
        """test function returning a struct"""
        input = """
        func getPerson() Person {
            return Person{name: "Alice", age: 25};
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 283))

    def test_invalid_return_without_value(self):
        """test return without value in non-void function"""
        input = """
        func getNumber() int {
            return;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 284))

    def test_function_call_with_boolean_args(self):
        """test function call with boolean arguments"""
        input = """
        func main() {
            result := checkCondition(true, false);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 285))

    def test_invalid_function_declaration(self):
        """test missing return type in function"""
        input = """
        func noReturn {
            return 5;
        };
        """
        expected = "Error on line 2 col 23: {"
        self.assertTrue(TestParser.checkParser(input, expected, 286))

    def test_multiple_struct_initialization(self):
        """test multiple struct initialization"""
        input = """
        var a, b Person = Person{name: "A"}, Person{name: "B"};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 287))

    def test_invalid_for_loop_syntax(self):
        """test invalid for loop syntax"""
        input = """
        func main() {
            for i := 0 i < 10; i += 1 {
                fmt.Println(i);
            };
        };
        """
        expected = "Error on line 3 col 24: i"
        self.assertTrue(TestParser.checkParser(input, expected, 288))

    def test_function_with_array_param(self):
        """test function with array parameter"""
        input = """
        func processArray(arr [5]int) {
            fmt.Println(arr[0]);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 289))

    def test_invalid_expression_in_return(self):
        """test invalid expression in return statement"""
        input = """
        func getNumber() int {
            return a +;
        };
        """
        expected = "Error on line 3 col 23: ;"
        self.assertTrue(TestParser.checkParser(input, expected, 290))

    def test_struct_initialization_with_missing_field(self):
        """test struct initialization missing a field"""
        input = """
        var p Person = Person{age: 30};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 291))

    def test_boolean_logical_expressions(self):
        """test boolean logical expressions"""
        input = """
        func main() {
            result := true && false || !true;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 292))

    def test_function_call_with_struct_param(self):
        """test function call with struct as parameter"""
        input = """
        func processPerson(p Person) {
            fmt.Println(p.name);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 293))

    def test_invalid_function_return_type(self):
        """test function with incorrect return type"""
        input = """
        func getName() string int {
            return "Alice";
        };
        """
        expected = "Error on line 2 col 31: int"
        self.assertTrue(TestParser.checkParser(input, expected, 294))

    def test_struct_with_array_field_initialization(self):
        """test struct containing array field initialization"""
        input = """
        type Student struct {
            grades [3]int;
        };

        var s Student = Student{grades: {90, 85, 88}};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 295))

    def test_function_call_inside_expression(self):
        """test function call inside an arithmetic expression"""
        input = """
        func main() {
            x := add(5, multiply(3, 4)) - 2;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 296))

    def test_nested_if_else_statements(self):
        """test nested if-else statements"""
        input = """
        func main() {
            if x > 10 {
                if y < 5 {
                    result := x - y;
                } else {
                    result := x + y;
                };
            } else {
                result := x * y;
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 297))

    def test_invalid_struct_syntax(self):
        """test invalid struct declaration"""
        input = """
        type Car struct {
            model string,
            year int;
        };
        """
        expected = "Error on line 3 col 25: ,"
        self.assertTrue(TestParser.checkParser(input, expected, 298))

    def test_array_assignment_in_function(self):
        """test assigning values to an array in function"""
        input = """
        func main() {
            arr := [3]int{1, 2, 3};
            arr[1] := 5;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 299))

    def test_malformed_for_loop(self):
        """test malformed for loop syntax"""
        input = """
        func main() {
            for i := 0; i < 10 i += 1 {
                fmt.Println(i);
            };
        };
        """
        expected = "Error on line 3 col 25: i"
        self.assertTrue(TestParser.checkParser(input, expected, 300))

    def test_function_returning_boolean(self):
        """test function returning boolean"""
        input = """
        func isEven(n int) bool {
            return n % 2 == 0;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 301))
