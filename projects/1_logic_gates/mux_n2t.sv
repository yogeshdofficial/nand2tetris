//TODO: More efficient gate can be builtusing only 4 NAND gates

module mux_n2t (
    input  logic a,
    input  logic b,
    input  logic sel,
    output logic out
);
    logic a_and_not_sel;
    logic b_and_sel;
    logic not_sel;

    not_n2t
      not_sel_gate (.a(sel), .out(not_sel));

    and_n2t
      a_and_not_sel_gate (
        .a   (a),
        .b   (not_sel),
        .out (a_and_not_sel)
    );

    and_n2t
      b_and_sel_gate (
        .a   (b),
        .b   (sel),
        .out (b_and_sel)
    );
    or_n2t
      or_gate (
        .a   (a_and_not_sel),
        .b   (b_and_sel),
        .out (out)

    );

endmodule
