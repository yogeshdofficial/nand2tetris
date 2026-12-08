module or_8_way (
    input  logic [15:0] in,
    output logic [15:0] out
);

  logic or_0_1;
  logic or_1_2;
  logic or_2_3;
  logic or_4_5;
  logic or_5_6;
  logic or_6_7;

  logic or_0_1_2_3;
  logic or_4_5_6_7;

  or_n2t or_0_1_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );
  or_n2t or_2_3_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );
  or_n2t or_0_1_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );
  or_n2t or_0_1_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );
  or_n2t or_0_1_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );
  or_n2t or_0_1_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );
  or_n2t or_0_1_gate (
      .a  (in[0]),
      .b  (in[1]),
      .out(or_0_1)
  );


endmodule
