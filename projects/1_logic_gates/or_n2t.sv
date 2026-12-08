module or_n2t (
    input  logic a,
    input  logic b,
    output logic out
);

  logic not_a;
  logic not_b;

  not_n2t not_a_gate (
      .a  (a),
      .out(not_a)
  );


  not_n2t not_b_gate (
      .a  (b),
      .out(not_b)
  );

  nand (out, not_a, not_b);


endmodule

