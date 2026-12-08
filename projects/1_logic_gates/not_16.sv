module not_16 (
    input  logic [15:0] in,
    output logic [15:0] out
);

    generate
        genvar i;
        for (i = 0; i < 16; i = i + 1) begin
            not_n2t
              not_gate (.a(in[i]), .out(out[i]));
        end
    endgenerate

endmodule
