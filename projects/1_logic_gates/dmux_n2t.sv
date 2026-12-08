module dmux_n2t (
    input  logic in,
    input  logic sel,
    output logic a,
    output logic b
);

    logic not_sel;

    not_n2t
      not_sel_gate (.a(sel), .out(not_sel));

    and_n2t
      in_and_not_sel_gate (
        .a   (in),
        .b   (not_sel),
        .out (a)
    );

    and_n2t
      in_and_sel_gate (
        .a   (in),
        .b   (sel),
        .out (b)
    );

endmodule
