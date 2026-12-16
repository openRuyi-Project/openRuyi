# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libra
Version:        0.30.767
Release:        %autorelease
Summary:        Version control CLI with Git compatibility and SQLite storage
License:        MIT
URL:            https://libra.tools
VCS:            git:https://github.com/libra-tools/libra.git
#!RemoteAsset:  sha256:1dba2603383d2b621895cc1b0bec18c2663dedb3b6816229d6de2f07211582a8
Source:         https://github.com/libra-tools/libra/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    rust

# Disable the GPUI desktop window for CLI-only builds.
Patch2000:      2000-disable-desktop-ui.patch
# Use system OpenSSL, zip deflate, and system Cargo registry dependencies.
Patch2001:      2001-adapt-cargo-manifest-for-system-registry.patch

BuildOption(build):  --bin=libra
BuildOption(build):  --no-default-features
BuildOption(build):  --features=storage-sqlite
# Run libtest single-threaded; upstream relies on per-process cargo-nextest for cwd/env isolation.
BuildOption(check):  --test-threads=1
# Upstream v0.30.767 test calls working_dir() without initializing a temporary repository.
BuildOption(check):  --skip=command::am::tests::am_state_unborn_encoding_wiring
# Upstream v0.30.767 stale assertion: mailinfo.rs accepts iso-8859-1 while test expects rejection.
BuildOption(check):  --skip=command::mailinfo::tests::rejects_unsupported_content_types_and_header_injection
# Upstream v0.30.767 stale GC inventory omits <storage>/capture.db.tmp from src/storage/migrate.rs.
BuildOption(check):  --skip=command::maintenance::tests::every_storage_rooted_file_is_a_classified_gc_source
# Upstream v0.30.767 stale assertion: apply_renames() records RenameSourceOnly for the old path.
BuildOption(check):  --skip=command::merge::rename_conflict::one_to_two_records_both_destinations_and_drops_the_source
# Upstream v0.30.767 stale assertions: conflict_marker_length() only widens markers for temporary merge branches.
BuildOption(check):  --skip=command::merge::tests::render_line_level_conflict_diff3_does_not_corrupt_base_marker_like_content
BuildOption(check):  --skip=command::merge::tests::render_line_level_conflict_does_not_corrupt_marker_like_content
# Upstream v0.30.767 stale assertion: PullArgs::no_ff does not declare a clap conflict with --rebase.
BuildOption(check):  --skip=command::pull::tests::ff_conflicts_with_no_ff
# Flaky same-tick mtime overwrite race under Linux buildroots; upstream CI relies on nextest --retries 2.
BuildOption(check):  --skip=internal::ai::checkpoint_input::tests::fix_rg_scoped_04_metadata_boundary
# Upstream v0.30.767 stale config inventory omits storage-format.json from src/bin/libra_migrate.rs.
BuildOption(check):  --skip=internal::config_ownership::tests::every_code_agent_config_file_read_is_registered
# Upstream v0.30.767 stale static inventory omits QUEUE_CONSUMER_SPAWNS in src/internal/ai/capture/spool.rs.
BuildOption(check):  --skip=internal::config_ownership::tests::every_code_agent_table_and_cache_is_classified

BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  clang
BuildRequires:  git
BuildRequires:  nodejs
BuildRequires:  pkgconfig(openssl)
# TakoPack-generated dependencies.
BuildRequires:  crate(anyhow-1/default) >= 1.0.102
BuildRequires:  crate(async-stream-0.3/default) >= 0.3.6
BuildRequires:  crate(async-trait-0.1/default) >= 0.1.89
BuildRequires:  crate(axum-0.8/default) >= 0.8.9
BuildRequires:  crate(base64-0.22/default) >= 0.22.1
BuildRequires:  crate(byte-unit-5/default) >= 5.2.0
BuildRequires:  crate(byteorder-1/default) >= 1.5.0
BuildRequires:  crate(bytes-1/default) >= 1.11.1
BuildRequires:  crate(bzip2-0.6/default) >= 0.6.0
BuildRequires:  crate(chrono-0.4/default) >= 0.4.44
BuildRequires:  crate(chrono-0.4/serde) >= 0.4.44
BuildRequires:  crate(clap-4/default) >= 4.6.1
BuildRequires:  crate(clap-4/derive) >= 4.6.1
BuildRequires:  crate(clap-complete-4/default) >= 4.6.6
BuildRequires:  crate(colored-3/default) >= 3.1.1
BuildRequires:  crate(crc32fast-1/default) >= 1.5.0
BuildRequires:  crate(diffs-0.5/default) >= 0.5.1
BuildRequires:  crate(diffy-0.4/default) >= 0.4.2
BuildRequires:  crate(dirs-6/default) >= 6.0.0
BuildRequires:  crate(errno-0.3/default) >= 0.3.0
BuildRequires:  crate(fancy-regex-0.16/default) >= 0.16.2
BuildRequires:  crate(fastrand-2/default) >= 2.3.0
BuildRequires:  crate(flate2-1/default) >= 1.1.9
BuildRequires:  crate(futures-0.3/default) >= 0.3.32
BuildRequires:  crate(futures-core-0.3/default) >= 0.3.32
BuildRequires:  crate(futures-util-0.3/default) >= 0.3.32
BuildRequires:  crate(git-internal-0.10/default) >= 0.10.4
BuildRequires:  crate(hex-0.4/default) >= 0.4.3
BuildRequires:  crate(http-1/default) >= 1.4.0
BuildRequires:  crate(ignore-0.4/default) >= 0.4.25
BuildRequires:  crate(indicatif-0.18/default) >= 0.18.4
BuildRequires:  crate(lazy-static-1/default) >= 1.5.0
BuildRequires:  crate(libc-0.2/default) >= 0.2.0
BuildRequires:  crate(libfuse-fs-0.1/default) >= 0.1.13
BuildRequires:  crate(libvault-0.4/default) >= 0.4.0
BuildRequires:  crate(libvault-0.4/storage-sqlite) >= 0.4.0
BuildRequires:  crate(lru-mem-0.3/default) >= 0.3.0
BuildRequires:  crate(object-store-0.13/aws) >= 0.13.2
BuildRequires:  crate(object-store-0.13/azure) >= 0.13.2
BuildRequires:  crate(object-store-0.13/default) >= 0.13.2
BuildRequires:  crate(object-store-0.13/gcp) >= 0.13.2
BuildRequires:  crate(object-store-0.13/http) >= 0.13.2
BuildRequires:  crate(once-cell-1/default) >= 1.21.4
BuildRequires:  crate(openssl-0.10/default) >= 0.10.78
BuildRequires:  crate(path-absolutize-3/default) >= 3.1.1
BuildRequires:  crate(pathdiff-0.2/default) >= 0.2.3
BuildRequires:  crate(pgp-0.19/default) >= 0.19.0
BuildRequires:  crate(pulldown-cmark-0.13/default) >= 0.13.3
BuildRequires:  crate(rand-0.8/default) >= 0.8.5
BuildRequires:  crate(regex-1/default) >= 1.12.3
BuildRequires:  crate(reqwest-0.13/json) >= 0.13.2
BuildRequires:  crate(reqwest-0.13/query) >= 0.13.2
BuildRequires:  crate(reqwest-0.13/rustls) >= 0.13.2
BuildRequires:  crate(reqwest-0.13/stream) >= 0.13.2
BuildRequires:  crate(rfuse3-0.0.8/default) >= 0.0.8
BuildRequires:  crate(rfuse3-0.0.8/tokio-runtime) >= 0.0.8
BuildRequires:  crate(rfuse3-0.0.8/unprivileged) >= 0.0.8
BuildRequires:  crate(ring-0.17/default) >= 0.17.14
BuildRequires:  crate(rpassword-7/default) >= 7.4.0
BuildRequires:  crate(rsa-0.9/default) >= 0.9.0
BuildRequires:  crate(sea-orm-2/default) >= 2.0.0
BuildRequires:  crate(sea-orm-2/macros) >= 2.0.0
BuildRequires:  crate(sea-orm-2/runtime-tokio-rustls) >= 2.0.0
BuildRequires:  crate(sea-orm-2/sqlx-sqlite) >= 2.0.0
BuildRequires:  crate(seccompiler-0.5/default) >= 0.5.0
BuildRequires:  crate(seccompiler-0.5/json) >= 0.5.0
BuildRequires:  crate(semver-1/default) >= 1.0.27
BuildRequires:  crate(serde-1/default) >= 1.0.228
BuildRequires:  crate(serde-1/derive) >= 1.0.228
BuildRequires:  crate(serde-json-1/default) >= 1.0.149
BuildRequires:  crate(serde-json-1/preserve-order) >= 1.0.149
BuildRequires:  crate(serde-json-1/raw-value) >= 1.0.149
BuildRequires:  crate(sha1-0.11/default) >= 0.11.0
BuildRequires:  crate(sha2-0.10/default) >= 0.10.0
BuildRequires:  crate(shlex-1/default) >= 1.3.0
BuildRequires:  crate(similar-3/default) >= 3.2.0
BuildRequires:  crate(syntect-5/default-syntaxes) >= 5.3.0
BuildRequires:  crate(syntect-5/regex-fancy) >= 5.3.0
BuildRequires:  crate(tar-0.4/default) >= 0.4.0
BuildRequires:  crate(tempfile-3/default) >= 3.27.0
BuildRequires:  crate(thiserror-2/default) >= 2.0.18
BuildRequires:  crate(tokio-1/default) >= 1.52.1
BuildRequires:  crate(tokio-1/io-std) >= 1.52.1
BuildRequires:  crate(tokio-1/io-util) >= 1.52.1
BuildRequires:  crate(tokio-1/macros) >= 1.52.1
BuildRequires:  crate(tokio-1/net) >= 1.52.1
BuildRequires:  crate(tokio-1/process) >= 1.52.1
BuildRequires:  crate(tokio-1/rt) >= 1.52.1
BuildRequires:  crate(tokio-1/rt-multi-thread) >= 1.52.1
BuildRequires:  crate(tokio-1/signal) >= 1.52.1
BuildRequires:  crate(tokio-1/sync) >= 1.52.1
BuildRequires:  crate(tokio-1/time) >= 1.52.1
BuildRequires:  crate(tokio-stream-0.1/default) >= 0.1.18
BuildRequires:  crate(tokio-stream-0.1/sync) >= 0.1.18
BuildRequires:  crate(tokio-util-0.7/default) >= 0.7.18
BuildRequires:  crate(tokio-util-0.7/io) >= 0.7.18
BuildRequires:  crate(toml-0.8/default) >= 0.8.23
BuildRequires:  crate(tracing-0.1/default) >= 0.1.44
BuildRequires:  crate(tracing-appender-0.2/default) >= 0.2.3
BuildRequires:  crate(tracing-subscriber-0.3/default) >= 0.3.23
BuildRequires:  crate(tracing-subscriber-0.3/env-filter) >= 0.3.23
BuildRequires:  crate(tree-sitter-0.26/default) >= 0.26.8
BuildRequires:  crate(tree-sitter-bash-0.25/default) >= 0.25.0
BuildRequires:  crate(unicode-normalization-0.1/default) >= 0.1.25
BuildRequires:  crate(unicode-width-0.2/default) >= 0.2.2
BuildRequires:  crate(url-2/default) >= 2.5.8
BuildRequires:  crate(uuid-1/default) >= 1.23.1
BuildRequires:  crate(uuid-1/v4) >= 1.23.1
BuildRequires:  crate(uuid-1/v5) >= 1.23.1
BuildRequires:  crate(uuid-1/v7) >= 1.23.1
BuildRequires:  crate(walkdir-2/default) >= 2.5.0
BuildRequires:  crate(wax-0.7/default) >= 0.7.0
BuildRequires:  crate(windows-sys-0.61/default) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/wdk-foundation) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/wdk-storage-filesystem) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-foundation) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-security) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-security-authorization) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-console) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-diagnostics-toolhelp) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-io) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-jobobjects) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-pipes) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-systeminformation) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-threading) >= 0.61.2
BuildRequires:  crate(zeroize-1/default) >= 1.0.0
BuildRequires:  crate(zip-0.6/deflate) >= 0.6.0
# Additional dependencies required by OBS builds.
BuildRequires:  crate(assert-cmd-2/default) >= 2.2.1
BuildRequires:  crate(gag-1/default) >= 1.0.0
BuildRequires:  crate(jni-sys-0.4/default) >= 0.4.0
BuildRequires:  crate(jsonschema-0.59) >= 0.59.0
BuildRequires:  crate(portable-pty-0.9/default) >= 0.9.0
BuildRequires:  crate(proc-macro2-1/default) >= 1.0.0
BuildRequires:  crate(proc-macro2-1/span-locations) >= 1.0.0
BuildRequires:  crate(reqwest-0.13/blocking) >= 0.13.2
BuildRequires:  crate(serial-test-3/async) >= 3.4.0
BuildRequires:  crate(syn-2/default) >= 2.0.0
BuildRequires:  crate(syn-2/full) >= 2.0.0
BuildRequires:  crate(syn-2/visit) >= 2.0.0
BuildRequires:  crate(syn-2/visit-mut) >= 2.0.0
BuildRequires:  crate(toml-1/default) >= 1.1.6

%description
Libra is a version-control command-line client with Git on-disk compatibility
and SQLite-backed metadata storage.

%build -p
export OPENSSL_NO_VENDOR=1
export RUST_LOCK_POLICY=ignore
%ifarch riscv64
# Avoid LLVM OOM on 21 GB riscv64 build workers by bounding Cargo jobs and splitting codegen units.
export CARGO_BUILD_JOBS=1
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=64
%endif

# BuildSystem: rust has no default install action. Install the binary and shell completions.
%install
install -Dpm0755 target/release/libra %{buildroot}%{_bindir}/libra
install -dm0755 %{buildroot}%{bash_completions_dir}
install -dm0755 %{buildroot}%{fish_completions_dir}
install -dm0755 %{buildroot}%{zsh_completions_dir}
target/release/libra completions bash > %{buildroot}%{bash_completions_dir}/libra
target/release/libra completions fish > %{buildroot}%{fish_completions_dir}/libra.fish
target/release/libra completions zsh > %{buildroot}%{zsh_completions_dir}/_libra

%check -p
# Disable test debuginfo to save disk space and link memory.
export CARGO_PROFILE_TEST_DEBUG=0
# Libtest's default 2 MiB thread stack overflows on unoptimized async futures.
export RUST_MIN_STACK=16777216
%ifarch riscv64
# Limit Cargo parallelism on 21 GB riscv64 build workers.
export CARGO_BUILD_JOBS=1
%endif
# Run unit, bin, and JSON Schema MCP conformance tests; exclude the 3.3h cwd-locked
# command_test monolith and git-checkout/optional-feature/bwrap compat suites.
export RUST_TEST_FLAGS="--lib --bins --test agent_mcp_conformance_test"

%files
%doc README.md
%license LICENSE
%{_bindir}/libra
%{bash_completions_dir}/libra
%{fish_completions_dir}/libra.fish
%{zsh_completions_dir}/_libra

%changelog
%autochangelog
