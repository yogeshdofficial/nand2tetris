// Behavioural reference models used ONLY to validate the generated cocotb tests.
`timescale 1ns/1ps

// ---- project 01 ----
module Not(input in, output out); assign out = ~in; endmodule
module And(input a, b, output out); assign out = a & b; endmodule
module Or(input a, b, output out); assign out = a | b; endmodule
module Xor(input a, b, output out); assign out = a ^ b; endmodule
module Mux(input a, b, sel, output out); assign out = sel ? b : a; endmodule
module DMux(input in, sel, output a, b); assign a = sel ? 1'b0 : in; assign b = sel ? in : 1'b0; endmodule
module Not16(input [15:0] in, output [15:0] out); assign out = ~in; endmodule
module And16(input [15:0] a, b, output [15:0] out); assign out = a & b; endmodule
module Or16(input [15:0] a, b, output [15:0] out); assign out = a | b; endmodule
module Mux16(input [15:0] a, b, input sel, output [15:0] out); assign out = sel ? b : a; endmodule
module Or8Way(input [7:0] in, output out); assign out = |in; endmodule
module Mux4Way16(input [15:0] a, b, c, d, input [1:0] sel, output reg [15:0] out);
  always @* case (sel) 0: out = a; 1: out = b; 2: out = c; default: out = d; endcase
endmodule
module Mux8Way16(input [15:0] a, b, c, d, e, f, g, h, input [2:0] sel, output reg [15:0] out);
  always @* case (sel) 0: out = a; 1: out = b; 2: out = c; 3: out = d; 4: out = e; 5: out = f; 6: out = g; default: out = h; endcase
endmodule
module DMux4Way(input in, input [1:0] sel, output a, b, c, d);
  assign a = in & (sel == 0); assign b = in & (sel == 1); assign c = in & (sel == 2); assign d = in & (sel == 3);
endmodule
module DMux8Way(input in, input [2:0] sel, output a, b, c, d, e, f, g, h);
  assign a = in & (sel == 0); assign b = in & (sel == 1); assign c = in & (sel == 2); assign d = in & (sel == 3);
  assign e = in & (sel == 4); assign f = in & (sel == 5); assign g = in & (sel == 6); assign h = in & (sel == 7);
endmodule

// ---- project 02 ----
module HalfAdder(input a, b, output sum, carry); assign {carry, sum} = a + b; endmodule
module FullAdder(input a, b, c, output sum, carry); assign {carry, sum} = a + b + c; endmodule
module Add16(input [15:0] a, b, output [15:0] out); assign out = a + b; endmodule
module Inc16(input [15:0] in, output [15:0] out); assign out = in + 1; endmodule
module ALU(input [15:0] x, y, input zx, nx, zy, ny, f, no,
           output [15:0] out, output zr, ng);
  wire [15:0] x1 = zx ? 16'd0 : x;
  wire [15:0] x2 = nx ? ~x1 : x1;
  wire [15:0] y1 = zy ? 16'd0 : y;
  wire [15:0] y2 = ny ? ~y1 : y1;
  wire [15:0] r  = f ? (x2 + y2) : (x2 & y2);
  assign out = no ? ~r : r;
  assign zr = (out == 16'd0);
  assign ng = out[15];
endmodule

// ---- project 03 ----
module Bit(input clk, in, load, output reg out);
  initial out = 0;
  always @(posedge clk) if (load) out <= in;
endmodule
module Register(input clk, input [15:0] in, input load, output reg [15:0] out);
  initial out = 0;
  always @(posedge clk) if (load) out <= in;
endmodule
module PC(input clk, input [15:0] in, input reset, load, inc, output reg [15:0] out);
  initial out = 0;
  always @(posedge clk)
    if (reset) out <= 0; else if (load) out <= in; else if (inc) out <= out + 1;
endmodule
module RAMGen #(parameter AW = 3) (input clk, input [15:0] in, input load, input [AW-1:0] address, output [15:0] out);
  reg [15:0] mem [0:(1<<AW)-1];
  integer i; initial for (i = 0; i < (1<<AW); i = i + 1) mem[i] = 0;
  always @(posedge clk) if (load) mem[address] <= in;
  assign out = mem[address];
endmodule
module RAM8(input clk, input [15:0] in, input load, input [2:0] address, output [15:0] out);
  RAMGen #(3) r(.*); endmodule
module RAM64(input clk, input [15:0] in, input load, input [5:0] address, output [15:0] out);
  RAMGen #(6) r(.*); endmodule
module RAM512(input clk, input [15:0] in, input load, input [8:0] address, output [15:0] out);
  RAMGen #(9) r(.*); endmodule
module RAM4K(input clk, input [15:0] in, input load, input [11:0] address, output [15:0] out);
  RAMGen #(12) r(.*); endmodule
module RAM16K(input clk, input [15:0] in, input load, input [13:0] address, output [15:0] out);
  RAMGen #(14) r(.*); endmodule

// ---- project 05 ----
module Ram16kMem(input clk, input [15:0] in, input load, input [13:0] address, output [15:0] out);
  reg [15:0] mem [0:16383];
  integer i; initial for (i = 0; i < 16384; i = i + 1) mem[i] = 0;
  always @(posedge clk) if (load) mem[address] <= in;
  assign out = mem[address];
endmodule
module ScreenMem(input clk, input [15:0] in, input load, input [12:0] address, output [15:0] out);
  reg [15:0] mem [0:8191];
  integer i; initial for (i = 0; i < 8192; i = i + 1) mem[i] = 0;
  always @(posedge clk) if (load) mem[address] <= in;
  assign out = mem[address];
endmodule

module Memory(input clk, input [15:0] in, input load, input [14:0] address,
              input [15:0] keyboard, output [15:0] out);
  wire ram_sel = ~address[14];
  wire scr_sel = address[14] & ~address[13];
  wire [15:0] ram_out, scr_out;
  Ram16kMem ram16k(.clk(clk), .in(in), .load(load & ram_sel), .address(address[13:0]), .out(ram_out));
  ScreenMem screen(.clk(clk), .in(in), .load(load & scr_sel), .address(address[12:0]), .out(scr_out));
  assign out = ram_sel ? ram_out : scr_sel ? scr_out : (address == 15'h6000) ? keyboard : 16'd0;
endmodule

module CPU(input clk, input [15:0] inM, instruction, input reset,
           output [15:0] outM, output writeM, output [14:0] addressM, output [14:0] pc);
  reg [15:0] a_reg, d_reg;
  reg [14:0] pc_reg;
  initial begin a_reg = 0; d_reg = 0; pc_reg = 0; end
  wire isC = instruction[15];
  wire [15:0] alu_out;
  wire zr, ng;
  ALU alu(.x(d_reg), .y(instruction[12] ? inM : a_reg),
          .zx(instruction[11]), .nx(instruction[10]), .zy(instruction[9]),
          .ny(instruction[8]), .f(instruction[7]), .no(instruction[6]),
          .out(alu_out), .zr(zr), .ng(ng));
  wire jmp = isC & ((instruction[2] & ng) | (instruction[1] & zr) | (instruction[0] & ~ng & ~zr));
  always @(posedge clk) begin
    if (!isC) a_reg <= instruction;
    else if (instruction[5]) a_reg <= alu_out;
    if (isC & instruction[4]) d_reg <= alu_out;
    if (reset) pc_reg <= 0;
    else if (jmp) pc_reg <= a_reg[14:0];
    else pc_reg <= pc_reg + 1;
  end
  assign outM = alu_out;
  assign writeM = isC & instruction[3];
  assign addressM = a_reg[14:0];
  assign pc = pc_reg;
endmodule

module ROM32K(input [14:0] address, output [15:0] out);
  reg [15:0] mem [0:32767];
  integer i; initial for (i = 0; i < 32768; i = i + 1) mem[i] = 0;
  assign out = mem[address];
endmodule

module Computer(input clk, input reset);
  reg [15:0] kbd;
  initial kbd = 0;
  wire [15:0] instruction, inM, outM;
  wire writeM;
  wire [14:0] addressM, pc;
  ROM32K rom(.address(pc), .out(instruction));
  CPU cpu(.clk(clk), .inM(inM), .instruction(instruction), .reset(reset),
          .outM(outM), .writeM(writeM), .addressM(addressM), .pc(pc));
  Memory memory(.clk(clk), .in(outM), .load(writeM), .address(addressM),
                .keyboard(kbd), .out(inM));
endmodule
