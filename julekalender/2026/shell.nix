with import <nixpkgs> { };
mkShell {
  packages = [
    nixd
    statix
    nixfmt

    ruff
    pyright
    pypy3
    (python3.withPackages (
      ps: with ps; [
        pandas
        matplotlib
        numpy
      ]
    ))
  ];
}
