# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           cargo-buckal
Version:        0.1.4
Release:        %autorelease
Summary:        Cargo subcommand for migrating Rust projects to Buck2
License:        MIT
URL:            https://github.com/buck2hub/cargo-buckal
#!RemoteAsset:  sha256:1d8fedcfa106ed5796237c2ae7a0123ac3687337231876a1f3cabbfddd7b4b30
Source0:        https://static.crates.io/crates/%{name}/%{version}/download#/%{name}-%{version}.tar.gz
BuildSystem:    rust

BuildRequires:  rust
BuildRequires:  rust-rpm-macros
# TakoPack-generated dependencies.
BuildRequires:  crate(allocative-0.3/default) >= 0.3.6
BuildRequires:  crate(anyhow-1/default) >= 1.0.100
BuildRequires:  crate(bincode-next-3/default) >= 3.1.1
BuildRequires:  crate(bincode-next-3/serde) >= 3.1.1
BuildRequires:  crate(bitflags-2/default) >= 2.10.0
BuildRequires:  crate(blake3-1/default) >= 1.8.2
BuildRequires:  crate(cargo-metadata-0.23/default) >= 0.23.1
BuildRequires:  crate(cargo-platform-0.3/default) >= 0.3.0
BuildRequires:  crate(cargo-util-schemas-0.14/default) >= 0.14.2
BuildRequires:  crate(clap-4/default) >= 4.5.41
BuildRequires:  crate(clap-4/derive) >= 4.5.41
BuildRequires:  crate(colored-3/default) >= 3.1.1
BuildRequires:  crate(daggy-0.9/default) >= 0.9.0
BuildRequires:  crate(fs-extra-1/default) >= 1.3.0
BuildRequires:  crate(globset-0.4/default) >= 0.4.18
BuildRequires:  crate(hex-0.4/default) >= 0.4.3
BuildRequires:  crate(home-0.5/default) >= 0.5.12
BuildRequires:  crate(include-dir-0.7/default) >= 0.7.4
BuildRequires:  crate(indicatif-0.18/default) >= 0.18.3
BuildRequires:  crate(indoc-2/default) >= 2.0.6
BuildRequires:  crate(inquire-0.9/default) >= 0.9.4
BuildRequires:  crate(itertools-0.15/default) >= 0.15.0
BuildRequires:  crate(log-0.4/default) >= 0.4.0
BuildRequires:  crate(phf-0.14/default) >= 0.14.0
BuildRequires:  crate(phf-0.14/macros) >= 0.14.0
BuildRequires:  crate(regex-1/default) >= 1.11.2
BuildRequires:  crate(reqwest-0.13/blocking) >= 0.13.4
BuildRequires:  crate(reqwest-0.13/default) >= 0.13.4
BuildRequires:  crate(reqwest-0.13/json) >= 0.13.4
BuildRequires:  crate(reqwest-0.13/query) >= 0.13.4
BuildRequires:  crate(rust-ini-0.21/default) >= 0.21.0
BuildRequires:  crate(ruzstd-0.9/default) >= 0.9.0
BuildRequires:  crate(semver-1/default) >= 1.0.26
BuildRequires:  crate(serde-1/default) >= 1.0.219
BuildRequires:  crate(serde-derive-1/default) >= 1.0.219
BuildRequires:  crate(serde-json-1/default) >= 1.0.143
BuildRequires:  crate(serde-starlark-0.1/default) >= 0.1.17
BuildRequires:  crate(sha1-0.11/default) >= 0.11.0
BuildRequires:  crate(sha2-0.11/default) >= 0.11.0
BuildRequires:  crate(starlark-syntax-0.14/default) >= 0.14.2
BuildRequires:  crate(toml-1/default) >= 1.1.5
BuildRequires:  crate(toml-edit-0.25/default) >= 0.25.13
BuildRequires:  crate(url-2/default) >= 2.5.8
BuildRequires:  crate(walkdir-2/default) >= 2.5.0
BuildRequires:  crate(windows-sys-0.61/default) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.2
# Additional dependencies required by OBS builds.
BuildRequires:  crate(jni-sys-0.4/default) >= 0.4.1
BuildRequires:  crate(tempfile-3/default) >= 3.0.0

%description
cargo-buckal is a Cargo subcommand that migrates Cargo workspaces and crates
to Buck2 build definitions, including support for Cargo build scripts.

%prep -a
rm -f Cargo.lock

%install
install -Dm0755 target/release/cargo-buckal %{buildroot}%{_bindir}/cargo-buckal

%check
# Integration test tests/resolve_dag.rs runs cargo metadata on fixtures referencing
# external crates.io dependencies unavailable offline; run upstream library unit tests.
cargo test --release --offline --lib

%files
%doc README.md
%license LICENSE
%{_bindir}/cargo-buckal

%changelog
%autochangelog
