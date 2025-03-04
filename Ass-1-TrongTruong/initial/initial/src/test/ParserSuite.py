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
        
    def test_expression_1(self):
         input = """
         /* Block comment example 
             /* Nested block comment */
         */
         //// Inline comment example
         var message string = "Hi";
         func start() {
             message := "Hello World";
             sum := 3 + 5;
         };"""
         expect = "successful"
         self.assertTrue(TestParser.checkParser(input, expect, 206))
        
    def test_expression_2(self):
         input = """
         var numbers = [4]int{10, 20, 30, 40}
         func compute(a, b int, text string) { // function parameters
             numbers[0] := 50
             numbers[1] := 60
             numbers[2] := 70
             numbers[3] := 80
             numbers[4] := 90
             array := [5]int{6,7,8,9,10}
         }
         """
         expect = "successful"
         self.assertTrue(TestParser.checkParser(input, expect, 207))
        
    def test_boolean_variables(self):
         input = """
         var isReady boolean = true;
         var isFinished boolean = false;
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 208))
        
    def test_integer_variables(self):
         input = """
         var num1 int = 10;
         var num2 int = 20;
         var hexVal int = 0xA;
         var octVal int = 0o7;
         var binVal int = 0b101;
         var binVal2 int = 0B101;
         var octVal2 int = 0O7;
         var hexVal2 int = 0X9;
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 209))
        
    def test_float_variables(self):
         input = """
         var pi float = 3.14;
         var exponent1 float = 2.5e3;
         var exponent2 float = 6.2e-4;
         var exponent3 float = 7.8E-5;
         var exponent4 float = 9.1e+3;
         var exponent5 float = 4.0E+2;
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 210))
        
    def test_string_variables(self):
         input = """
         var greeting string = "Hi there";
         var multiline string = "Line1\\nLine2";
         var tabbed string = "Tab\\tseparated";
         var backslash string = "Backslash\\test";
         var quote string = "Quote\\" test";
         var carriage string = "Carriage\\rreturn";
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 211))
        
    def test_struct_declaration(self):
         input = """
         type Animal struct {
             species string;
             lifespan int;
         };
        
         var pet Animal = Animal{species: "Dog", lifespan: 15};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 212))
        
    def test_array_declaration_1(self):
         input = """
         var primes = [5]int{2,3,5,7,11};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 213))
        
    def test_array_declaration_2(self):
         input = """
         var matrix = [3][3]int{{1,2,3}, {4,5,6}, {7,8,9}};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 214))
        
    def test_struct_array(self):
         input = """
         type Car struct {
             brand string;
             year int;
         };
        
         var garage = [2]Car{Car{brand: "Toyota", year: 2010}, Car{brand: "Ford", year: 2018}};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 215))
        
    def test_string_array(self):
         input = """
         var words = [4]string{"Apple", "Banana", "Cherry", "Date"};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 216))
        
    def test_float_array(self):
         input = """
         var decimals = [4]float{0.1, 0.2, 0.3, 0.4};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 217))
        
    def test_boolean_array(self):
         input = """
         var flags = [3]bool{true, false, true};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 218))
        
    def test_struct_array_2(self):
         input = """
         type Book struct {
             title string;
             pages int;
         };
        
         var library = [2]Book{Book{title: "1984", pages: 328}, Book{title: "Brave New World", pages: 311}};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 219))
        
    def test_nested_struct_array(self):
         input = """
         type Contact struct {
             numbers [2]string;
             email string;
         };
        
         var contacts = [2]Contact{Contact{numbers: [2]string{"123456789", "987654321"}, email: "john@example.com"}, Contact{numbers: [2]string{"456789123", "321987654"}, email: "alice@example.com"}};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 220))

    def test_array_boolean(self):
         """test array of booleans"""
         input = """
         var states = [3]bool{false, true, false};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 221))

    def test_proc_no_return(self):
         """test procedure without return value"""
         input = """
         func showText() {
             fmt.Println("Welcome to MiniGo!");
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 222))

    def test_proc_with_return(self):
         """test procedure with return value"""
         input = """
         func multiply(n int) int {
             return n * n;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 223))

    def test_proc_with_params(self):
         """test procedure with multiple parameters"""
         input = """
         func sum(a int, b int) int {
             return a + b;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 224))

    def test_method_invocation(self):
         """test method call"""
         input = """
         func main() {
             total := sum(4, 6);
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 225))

    def test_condition_check(self):
         """test if statement"""
         input = """
         func main() {
             if num < 20 {
                 value := num * 2;
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 226))

    def test_condition_else(self):
         """test if-else statement"""
         input = """
         func main() {
             if score >= 50 {
                 grade := "Pass";
             } else {
                 grade := "Fail";
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 227))

    def test_nested_conditions(self):
         """test nested if statements"""
         input = """
         func main() {
             if age > 18 {
                 if age < 30 {
                     category := "Young Adult";
                 };
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 228))

    def test_loop_for(self):
         """test for loop"""
         input = """
         func main() {
             for i := 1; i <= 5; i += 1 {
                 fmt.Println(i * 2);
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 229))

    def test_loop_while_style(self):
         """test for loop behaving like while"""
         input = """
         func main() {
             for count > 0 {
                 count -= 2;
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 230))

    def test_loop_control(self):
         """test break and continue"""
         input = """
         func main() {
             for j := 1; j <= 15; j += 1 {
                 if j == 10 {
                     break;
                 };
                 if j % 3 == 0 {
                     continue;
                 };
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 231))

    def test_proc_return_value(self):
         """test return statement"""
         input = """
         func getNumber() int {
             return 99;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 232))

    def test_proc_return_void(self):
         """test return in void function"""
         input = """
         func exitProgram() {
             return;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 233))

    def test_array_access(self):
         """test array indexing"""
         input = """
         func main() {
             nums := [4]int{10, 20, 30, 40};
             val := nums[1];
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 234))

    def test_struct_methods(self):
         """test struct with methods"""
         input = """
         type Car struct {
             speed int;
             brand string;
         };

         func (c Car) GetSpeed() int {
             return c.speed;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 235))

    def test_interface_def(self):
         """test interface definition"""
         input = """
         type Vehicle interface {
             getSpeed() int;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 236))

    def test_struct_implements_interface(self):
         """test struct implementing an interface"""
         input = """
         type Bike struct {
             maxSpeed int;
         };

         func (b Bike) getSpeed() int {
             return b.maxSpeed;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 237))

    def test_proc_returning_struct(self):
         """test function returning a struct"""
         input = """
         func createCar() Car {
             return Car{speed: 120, brand: "Toyota"};
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 238))

    def test_expr_complex(self):
         """test complex arithmetic expression"""
         input = """
         func main() {
             result := (x - y) / (z + w) * 2;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 239))

    def test_proc_call_with_array(self):
         """test function call with array"""
         input = """
         func totalSum(arr [4]int) int {
             sum := 0;
             for i := 0; i < 4; i += 1 {
                 sum += arr[i];
             };
             return sum;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 240))

    def test_list_declaration(self):
        """test list declaration"""
        input = """
        var values = [3]float{1.1, 2.2, 3.3};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 241))

    def test_embedded_struct(self):
        """test embedded struct"""
        input = """
        type Location struct {
            country string;
            postal int;
        };

        type Employee struct {
            fullName string;
            location Location;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 242))

    def test_struct_with_list(self):
        """test struct containing a list"""
        input = """
        type Library struct {
            books [20]string;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 243))

    def test_expression_assignment(self):
        """test assignment using complex expressions"""
        input = """
        func compute() {
            x := (y - z) * w + v;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 244))

    def test_logical_conditions(self):
        """test logical conditions"""
        input = """
        func check() {
            flag := (x || y) && (!z);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 245))

    def test_function_returns_list(self):
        """test function returning a list"""
        input = """
        func fetchNumbers() [4]int {
            return [4]{5, 6, 7, 8};
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 246))

    def test_blank_struct(self):
        """test blank struct"""
        input = """
        type Placeholder struct {};
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 247))

    def test_malformed_function(self):
        """test function with incorrect syntax"""
        input = """
        func brokenFunc {
            return -1;
        };
        """
        expected = "Error on line 2 col 25: {"
        self.assertTrue(TestParser.checkParser(input, expected, 248))

    def test_method_invocation(self):
        """test method invocation with parameters"""
        input = """
        func compute() {
            output := multiply(2 + 5, 8 - 3);
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 249))

    def test_string_special_chars(self):
        """test string with special characters"""
        input = """
        var text string = "Line1\\nLine2\\tTabbed\\rBackspace";
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 250))

    def test_struct_with_function(self):
        """test struct with a function"""
        input = """
        type Square struct {
            side float;
        };

        func (s Square) area() float {
            return s.side * s.side;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 251))

    def test_wrong_list_syntax(self):
        """test incorrect list initialization"""
        input = """
        var elements = [4 float{2.5, 3.5, 4.5, 5.5};
        """
        expected = "Error on line 2 col 27: float"
        self.assertTrue(TestParser.checkParser(input, expected, 252))

    def test_complex_iteration(self):
        """test complex iteration loop"""
        input = """
        func iterate() {
            for j := 1; j <= 50; j += 5 {
                fmt.Print(j);
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 253))

    def test_multi_return_func(self):
        """test function with multiple return values"""
        input = """
        func getDimensions() (float, float) {
            return 3.14, 2.71;
        };
        """
        expected = "Error on line 2 col 30: ("
        self.assertTrue(TestParser.checkParser(input, expected, 254))

    def test_loop_within_loop(self):
        """test nested loops"""
        input = """
        func nestedLoops() {
            for m := 0; m < 7; m += 1 {
                for n := 0; n < 4; n += 1 {
                    fmt.Print(m, n);
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 255))

    def test_protocol_with_method(self):
        """test protocol defining a method"""
        input = """
        type Drawable interface {
            render() void;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 256))

    def test_early_exit_loop(self):
        """test break inside a loop"""
        input = """
        func checkLoop() {
            for index := 1; index < 15; index += 1 {
                if index == 8 {
                    break;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 257))

    def test_skip_iteration(self):
        """test continue inside a loop"""
        input = """
        func skipEven() {
            for num := 1; num < 20; num += 1 {
                if num % 3 == 0 {
                    continue;
                };
            };
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 258))

    def test_struct_with_list_member(self):
        """test struct containing a list field"""
        input = """
        type Course struct {
            scores [6]float;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 259))

    def test_function_with_default_output(self):
        """test function returning a default output"""
        input = """
        func returnOne() int {
            return 1;
        };
        """
        expected = "successful"
        self.assertTrue(TestParser.checkParser(input, expected, 260))

    def test_invalid_function_signature(self):
         """test function with incorrect return types"""
         input = """
         func compute() float bool {
             return 3.14;
         };
         """
         expected = "Error on line 2 col 31: bool"
         self.assertTrue(TestParser.checkParser(input, expected, 261))

    def test_array_initialization_with_expressions(self):
         """test array initialized with expressions"""
         input = """
         var values = [3]int{square(2), cube(3), double(4)};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 262))

    def test_break_statement_outside_loop(self):
         """test invalid break statement outside loop"""
         input = """
         func execute() {
             break;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 263))
        
    def test_continue_statement_outside_loop(self):
         """test invalid continue statement outside loop"""
         input = """
         func execute() {
             continue;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 264))

    def test_multiple_variable_assignments(self):
         """test multiple variable assignments in one statement"""
         input = """
         var a, b, c float = 1.1, 2.2, 3.3;
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 265))

    def test_chained_function_calls(self):
         """test function calls within another function call"""
         input = """
         func execute() {
             result := max(10, min(5, 3));
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 266))

    def test_array_indexing_with_math_operations(self):
         """test array indexing combined with arithmetic expressions"""
         input = """
         func execute() {
             sum := data[1] + data[4] * 7;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 267))

    def test_struct_with_integer_field(self):
         """test struct containing an integer field"""
         input = """
         type Person struct {
             age int;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 268))

    def test_for_loop_with_conditional_break(self):
         """test for loop containing break inside condition"""
         input = """
         func execute() {
             for i := 0; i < 10; i += 1 {
                 if i == 3 {
                     break;
                 };
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 269))

    def test_malformed_array_declaration(self):
         """test incorrect array declaration syntax"""
         input = """
         var data = [4]int{1, 2, 3, 4;
         """
         expected = "Error on line 2 col 38: ;"
         self.assertTrue(TestParser.checkParser(input, expected, 270))

    def test_nested_loops_with_conditional_continue(self):
         """test nested loops with continue statement inside condition"""
         input = """
         func execute() {
             for x := 0; x < 5; x += 1 {
                 for y := 0; y < 3; y += 1 {
                     if y == 1 {
                         continue;
                     };
                 };
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 271))

    def test_function_with_invalid_default_parameters(self):
         """test function declaration with incorrect default parameter syntax"""
         input = """
         func welcome(user string = "Anonymous") {
             print("Hello, " + user);
         };
         """
         expected = "Error on line 2 col 35: ="
         self.assertTrue(TestParser.checkParser(input, expected, 272))

    def test_function_with_no_body(self):
         """test function declared with empty body"""
         input = """
         func noop() {};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 273))

    def test_interface_with_method_definitions(self):
         """test interface containing multiple methods"""
         input = """
         type Drawable interface {
             draw() void;
             resize() void;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 274))

    def test_struct_with_method_usage(self):
         """test struct object calling a method"""
         input = """
         func execute() {
             circle := Circle{radius: 7};
             area := circle.calculateArea();
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 275))

    def test_invalid_function_return_type(self):
         """test function with mismatched return types"""
         input = """
         func invalid() string double {
             return "A";
         };
         """
         expected = "Error on line 2 col 32: double"
         self.assertTrue(TestParser.checkParser(input, expected, 276))

    def test_empty_array_declaration(self):
         """test declaring an empty array"""
         input = """
         var numbers = [6]int{};
         """
         expected = "Error on line 2 col 31: }"
         self.assertTrue(TestParser.checkParser(input, expected, 277))

    def test_boolean_expression_evaluation(self):
         """test logical expressions involving boolean variables"""
         input = """
         func execute() {
             check := flag1 || flag2 && !flag3;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 278))

    def test_struct_with_2d_array_field(self):
         """test struct containing a two-dimensional array"""
         input = """
         type Grid struct {
             cells [4][4]bool;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 279))

    def test_invalid_struct_instantiation(self):
         """test struct instantiation with incorrect syntax"""
         input = """
         var student = Student{name "Alice", grade: 90};
         """
         expected = "Error on line 2 col 37: \"Alice\""
         self.assertTrue(TestParser.checkParser(input, expected, 280))

    def test_function_with_math_operation(self):
         """test function performing a mathematical operation"""
         input = """
         func compute() float {
             return (x - y) / z;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 281))

    def test_struct_with_list_field(self):
         """test struct containing a list field"""
         input = """
         type Employee struct {
             salaries [10]float;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 282))

    def test_function_returning_custom_type(self):
         """test function returning a custom type"""
         input = """
         func getBook() Book {
             return Book{title: "Python Guide", pages: 450};
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 283))

    def test_invalid_return_without_expression(self):
         """test return without expression in non-void function"""
         input = """
         func fetchData() string {
             return;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 284))

    def test_function_call_with_numeric_args(self):
         """test function call with numeric arguments"""
         input = """
         func main() {
             value := calculateSum(10, 20);
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 285))

    def test_invalid_function_missing_return_type(self):
         """test missing return type in function"""
         input = """
         func missingType {
             return "data";
         };
         """
         expected = "Error on line 2 col 27: {"
         self.assertTrue(TestParser.checkParser(input, expected, 286))

    def test_multiple_instance_initialization(self):
         """test multiple variable initialization"""
         input = """
         var p1, p2 User = User{name: "John"}, User{name: "Doe"};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 287))

    def test_invalid_for_loop_syntax(self):
         """test invalid for loop syntax"""
         input = """
         func main() {
             for i := 1 i <= 20; i+=1 {
                 fmt.Println(i);
             };
         };
         """
         expected = "Error on line 3 col 25: i"
         self.assertTrue(TestParser.checkParser(input, expected, 288))

    def test_function_with_string_array_param(self):
         """test function with string array parameter"""
         input = """
         func displayNames(names [3]string) {
             fmt.Println(names[1]);
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 289))

    def test_invalid_expression_in_return(self):
         """test invalid expression in return statement"""
         input = """
         func computeValue() int {
             return a *;
         };
         """
         expected = "Error on line 3 col 24: ;"
         self.assertTrue(TestParser.checkParser(input, expected, 290))

    def test_struct_initialization_with_partial_fields(self):
         """test struct initialization with missing fields"""
         input = """
         var car Vehicle = Vehicle{model: "Sedan"};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 291))

    def test_boolean_logic_expressions(self):
         """test boolean logic expressions"""
         input = """
         func main() {
             flag := (true || false) && !false;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 292))

    def test_function_call_with_struct_argument(self):
         """test function call with struct as an argument"""
         input = """
         func showProfile(user Profile) {
             fmt.Println(user.username);
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 293))

    def test_invalid_function_with_multiple_return_types(self):
         """test function with incorrect return type declaration"""
         input = """
         func fetchInfo() bool string {
             return true;
         };
         """
         expected = "Error on line 2 col 32: string"
         self.assertTrue(TestParser.checkParser(input, expected, 294))

    def test_struct_with_array_field_assignment(self):
         """test struct with array field assignment"""
         input = """
         type Product struct {
             prices [3]float;
         };

         var item Product = Product{prices: {9.99, 19.99, 29.99}};
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 295))

    def test_function_call_inside_complex_expression(self):
         """test function call inside a mathematical expression"""
         input = """
         func main() {
             result := subtract(15, add(4, 6)) * 2;
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 296))

    def test_nested_conditional_statements(self):
         """test nested if-else conditions"""
         input = """
         func main() {
             if a == 5 {
                 if b > 0 {
                     output := a + b;
                 } else {
                     output := a - b;
                 };
             } else {
                 output := a * b;
             };
         };
         """
         expected = "successful"
         self.assertTrue(TestParser.checkParser(input, expected, 297))

    def test_invalid_struct_field_separator(self):
         """test struct declaration with incorrect separator"""
         input = """
         type Laptop struct {
             brand string;
             year int,
         };
         """
         expected = "Error on line 4 col 22: ,"
         self.assertTrue(TestParser.checkParser(input, expected, 298))
