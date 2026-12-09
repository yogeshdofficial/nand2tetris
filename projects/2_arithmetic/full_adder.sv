// FullAdder (Arithmetic)
module full_adder (
    input  logic a,
    input  logic b,
    input  logic c,
    output logic sum,
    output logic carry
);

    logic sum_ab;
    logic carry_ab;

    half_adder
      a_half_adder_b_gate (
        .a     (a),
        .b     (b),
        .sum   (sum_ab),
        .carry (carry_ab)
    );


    logic carry_abc;

    half_adder
      half_adder (
        .a     (sum_ab),
        .b     (c),
        .sum   (sum),
        .carry (carry_abc)
    );

    or_n2t
      or_n2t (
        .a   (carry_ab),
        .b   (carry_abc),
        .out (carry)
    );

endmodule
