with import <nixpkgs> { };
mkShell {
  packages = [
    kotlin
    jdk21
  ];
}
