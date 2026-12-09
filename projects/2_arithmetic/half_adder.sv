// HalfAdder (Arithmetic)
module half_adder (
    input  logic a,
    input  logic b,
    output logic sum,
    output logic carry
);

    xor_n2t
      xor_n2t (
        .a   (a),
        .b   (b),
        .out (sum)
    );

    and_n2t
      and_n2t (
        .a   (a),
        .b   (b),
        .out (carry)
    );

endmodule
