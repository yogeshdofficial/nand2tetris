module not_n2t (
    input  logic a,
    output logic out
);
    nand (out, a, a);



endmodule
