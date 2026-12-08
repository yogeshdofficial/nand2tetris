module and_16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    output logic [15:0] out
);

    generate
        genvar i;
        for (i = 0; i < 16; i = i + 1) begin
            and_n2t
              and_gate (
                .a   (a[i]),
                .b   (b[i]),
                .out (out[i])
            );
        end
    endgenerate

endmodule
