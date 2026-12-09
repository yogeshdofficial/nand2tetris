//TODO: More efficient gate can be builtusing only 4 NAND gates

module xor_n2t (
    input  logic a,
    input  logic b,
    output logic out



);
    logic a_and_not_b;
    logic not_a_and_b;
    logic not_a;
    logic not_b;

    not_n2t
      not_a_gate (.a(a), .out(not_a));

    not_n2t
      not_b_gate (.a(b), .out(not_b));


    and_n2t
      a_and_not_b_gate (
        .a   (a),
        .b   (not_b),
        .out (a_and_not_b)
    );

    and_n2t
      not_a_and_b_gate (
        .a   (not_a),
        .b   (b),
        .out (not_a_and_b)
    );

    or_n2t
      or_gate (
        .a   (a_and_not_b),
        .b   (not_a_and_b),
        .out (out)
    );

endmodule
