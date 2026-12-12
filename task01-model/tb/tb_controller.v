`timescale 1ns/1ps
module tb_controller;
    reg clk = 0, reset = 1, enable = 0, input_a = 0, input_b = 0;
    wire y;
    reg [4:0] vec [0:15];
    integer i, passed = 0, failed = 0;

    controller dut (.clk(clk), .reset(reset), .enable(enable),
                    .input_a(input_a), .input_b(input_b), .y(y));
    always #5 clk = ~clk;

    task check(input [8*24-1:0] name, input exp);
        begin
            if (y === exp) passed = passed + 1; else failed = failed + 1;
            $display("%0s: expected=%b observed=%b %s", name, exp, y,
                     (y === exp) ? "PASS" : "FAIL");
        end
    endtask

    task step(input [3:0] in, input exp, input [8*24-1:0] name);
        begin
            @(negedge clk); {reset, enable, input_a, input_b} = in;
            @(posedge clk); #1; check(name, exp);
        end
    endtask

    initial begin
        $dumpfile("results/controller.vcd");
        $dumpvars(0, tb_controller);
        $readmemb("work/vectors.mem", vec);
        step(4'b1000, 0, "power-up reset");
        for (i = 0; i < 16; i = i + 1) begin
            $write("T%0d ", i + 1);
            step(vec[i][4:1], vec[i][0], "truth-table row");
        end
        step(4'b0111, 1, "set y");
        step(4'b0011, 0, "disable clears");
        step(4'b0111, 1, "set y again");
        @(negedge clk); reset = 1; #1; check("reset waits for edge", 1);
        @(posedge clk); #1; check("reset applies on edge", 0);
        step(4'b0111, 1, "recovers after reset");
        @(negedge clk); input_b = 0; #1; check("output is registered", 1);
        $display("Summary: %0d PASS, %0d FAIL", passed, failed);
        $finish;
    end
endmodule
