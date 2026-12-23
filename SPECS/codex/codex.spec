# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           codex
Version:        0.179.0
Release:        %autorelease
Summary:        OpenAI Codex coding agent for the terminal
License:        Apache-2.0 AND MIT AND Unicode-3.0 AND MPL-2.0 AND ISC AND BSD-3-Clause AND Zlib AND BSD-2-Clause AND CC0-1.0 AND CDLA-Permissive-2.0 AND bzip2-1.0.6 AND 0BSD
URL:            https://github.com/openai/codex
VCS:            git:https://github.com/openai/codex.git
#!RemoteAsset:  sha256:98ef2037f59f44e1f2063ec21db3db1ea317a92c73aba212ee05a7d3227f6f57
Source0:        https://github.com/openai/codex/archive/refs/tags/rust-v%{version}.tar.gz#/%{name}-rust-v%{version}.tar.gz
#!RemoteAsset:  sha256:a4b41888778771b63e26fd2b37b7d64a157e5f1d8450529e5e0e3da79071e129
Source1:        https://github.com/chainsx/openRuyi/raw/codex-vendor/codex-vendor.tar.xz
BuildSystem:    rust

Patch2000:      2000-drop-v8-code-mode.patch
Patch2001:      2001-system-libzstd.patch
Patch2002:      2002-no-startup-update-check.patch
Patch2003:      2003-disable-daemon-auto-update.patch

BuildRequires:  cargo
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  rust >= 1.99
BuildRequires:  rust-rpm-macros
BuildRequires:  tar
BuildRequires:  xz
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(oniguruma) >= 6.9.3
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(protobuf)
BuildRequires:  pkgconfig(sqlite3) >= 3.34.1
BuildRequires:  zstd

Requires:       bubblewrap
Requires:       git-core
Recommends:     ripgrep

%description
Codex is OpenAI's coding agent for the terminal. It reads and edits code in
the current directory, runs commands in a sandbox, and drives common
developer workflows from the command line.

%prep
%autosetup -p1 -n %{name}-rust-v%{version}
rm -f codex-rs/rust-toolchain.toml
rm -rf codex-rs/vendor
tar -xJf %{SOURCE1} -C codex-rs
rm -rf codex-rs/v8-poc codex-rs/code-mode-runtime codex-rs/code-mode-host

%build
export CODEX_SKIP_BWRAP_BUILD=1
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export RUSTONIG_SYSTEM_LIBONIG=1
export CARGO_PROFILE_RELEASE_LTO=off
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export PROTOC=%{_bindir}/protoc
cd codex-rs
cargo build --offline --locked --release --bin codex -p codex-cli

%install
pkgdir=%{_libexecdir}/codex
install -D -m 0755 codex-rs/target/release/codex %{buildroot}$pkgdir/bin/codex
install -d -m 0755 %{buildroot}$pkgdir/codex-resources %{buildroot}$pkgdir/codex-path
printf '#!/bin/sh\necho "codex-code-mode-host is not built in this package" >&2\nexit 1\n' > %{buildroot}$pkgdir/bin/codex-code-mode-host
printf '#!/bin/sh\nexec %{_bindir}/bwrap "$@"\n' > %{buildroot}$pkgdir/codex-resources/bwrap
printf '#!/bin/sh\nexec %{_bindir}/rg "$@"\n' > %{buildroot}$pkgdir/codex-path/rg
chmod 0755 %{buildroot}$pkgdir/bin/codex-code-mode-host %{buildroot}$pkgdir/codex-resources/bwrap %{buildroot}$pkgdir/codex-path/rg

target=$(rustc -vV | sed -n 's/^host: //p')
cat > %{buildroot}$pkgdir/codex-package.json <<'JSONEOF'
{
  "layoutVersion": 1,
  "version": "%{version}",
  "target": "__TARGET__",
  "variant": "codex",
  "entrypoint": "bin/codex",
  "resourcesDir": "codex-resources",
  "pathDir": "codex-path"
}
JSONEOF
sed -i "s/__TARGET__/$target/" %{buildroot}$pkgdir/codex-package.json

install -d -m 0755 %{buildroot}%{_bindir}
ln -s ../libexec/codex/bin/codex %{buildroot}%{_bindir}/codex

install -d -m 0755 %{buildroot}%{_datadir}/bash-completion/completions
install -d -m 0755 %{buildroot}%{_datadir}/fish/vendor_completions.d
install -d -m 0755 %{buildroot}%{_datadir}/zsh/site-functions
codex-rs/target/release/codex completion bash > %{buildroot}%{_datadir}/bash-completion/completions/codex
codex-rs/target/release/codex completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/codex.fish
codex-rs/target/release/codex completion zsh > %{buildroot}%{_datadir}/zsh/site-functions/_codex

%check
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export RUSTONIG_SYSTEM_LIBONIG=1
export PROTOC=%{_bindir}/protoc
cd codex-rs
cargo test --offline --locked --release -p codex-protocol -p codex-apply-patch -p codex-execpolicy -p codex-file-search -p codex-config
%{buildroot}%{_bindir}/codex --version

%files
%license LICENSE NOTICE
%doc README.md CHANGELOG.md docs/
%{_bindir}/codex
%{_libexecdir}/codex/
%{_datadir}/bash-completion/completions/codex
%{_datadir}/fish/vendor_completions.d/codex.fish
%{_datadir}/zsh/site-functions/_codex

%changelog
%autochangelog
