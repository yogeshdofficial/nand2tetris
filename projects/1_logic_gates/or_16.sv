module or_16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    output logic [15:0] out
);

    generate
        genvar i;
        for (i = 0; i < 16; i = i + 1) begin
            or_n2t
              or_gate (
                .a   (a[i]),
                .b   (b[i]),
                .out (out[i])
            );
        end
    endgenerate

endmodule
