module and_n2t (
    input  logic a,
    input  logic b,
    output logic out
);

  logic nand_result;

  nand (nand_result, a, b);

  not_n2t not_gate (
      .a  (nand_result),
      .out(out)
  );


endmodule
