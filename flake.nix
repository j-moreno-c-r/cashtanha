{
  description = "castanhas";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = with pkgs; [
            python314
            uv
            
            # Use system libsecp256k1 instead of building from source
            secp256k1
            
            # Build tools (still needed)
            automake
            autoconf
            libtool
            pkg-config
            file
            gcc
            gnumake
            gmp
            libffi
          ];
          
          shellHook = ''
            echo "Development environment loaded"
            echo "Python: $(python --version)"
            echo "uv: $(uv --version)"
            
            # Help pkg-config find secp256k1
            export PKG_CONFIG_PATH="${pkgs.secp256k1}/lib/pkgconfig:$PKG_CONFIG_PATH"
          '';
        };
      }
    );
}