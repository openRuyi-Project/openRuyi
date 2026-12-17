# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xiang'ao Liu <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           greetd
Version:        0.10.3
Release:        %autorelease
Summary:        Minimal and flexible login manager daemon
License:        GPL-3.0-only
URL:            https://sr.ht/~kennylevinsen/greetd/
VCS:            git:https://git.sr.ht/~kennylevinsen/greetd
#!RemoteAsset:  sha256:ee5cb70e0add4ca9c9fe57e47581ab0002d44c07743fb5492469f3b570db640b
Source0:        https://git.sr.ht/~kennylevinsen/greetd/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        greetd.sysusers
Source2:        greetd.pam
Source3:        greetd-greeter.pam
Source4:        config.toml
BuildSystem:    rust

BuildOption(build):  -p greetd -p agreety

BuildRequires:  rust
BuildRequires:  cargo
BuildRequires:  rust-rpm-macros
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(pam)
BuildRequires:  systemd-rpm-macros
BuildRequires:  scdoc
BuildRequires:  crate(async-trait-0.1) >= 0.1.92
BuildRequires:  crate(bitflags-2) >= 2.13.1
BuildRequires:  crate(bytes-1) >= 1.12.1
BuildRequires:  crate(cfg-if-1) >= 1.0.4
BuildRequires:  crate(enquote-1) >= 1.1.0
BuildRequires:  crate(errno-0.3) >= 0.3.14
BuildRequires:  crate(getopts-0.2) >= 0.2.24
BuildRequires:  crate(itoa-1) >= 1.0.18
BuildRequires:  crate(libc-0.2) >= 0.2.191
BuildRequires:  crate(memchr-2) >= 2.8.3
BuildRequires:  crate(mio-1) >= 1.2.0
BuildRequires:  crate(nix-0.27) >= 0.27.1
BuildRequires:  crate(pam-sys-0.5) >= 0.5.6
BuildRequires:  crate(pin-project-lite-0.2) >= 0.2.17
BuildRequires:  crate(proc-macro2-1) >= 1.0.107
BuildRequires:  crate(quote-1) >= 1.0.47
BuildRequires:  crate(rpassword-5) >= 5.0.1
BuildRequires:  crate(serde-1) >= 1.0.229
BuildRequires:  crate(serde-core-1) >= 1.0.229
BuildRequires:  crate(serde-derive-1) >= 1.0.229
BuildRequires:  crate(serde-json-1) >= 1.0.151
BuildRequires:  crate(signal-hook-registry-1) >= 1.4.8
BuildRequires:  crate(socket2-0.6) >= 0.6.3
BuildRequires:  crate(syn-2) >= 2.0.119
BuildRequires:  crate(syn-3) >= 3.0.9
BuildRequires:  crate(thiserror-1) >= 1.0.69
BuildRequires:  crate(thiserror-impl-1) >= 1.0.69
BuildRequires:  crate(tokio-1) >= 1.53.1
BuildRequires:  crate(tokio-macros-2) >= 2.7.0
BuildRequires:  crate(unicode-ident-1) >= 1.0.24
BuildRequires:  crate(unicode-width-0.2) >= 0.2.2
BuildRequires:  crate(wasi-0.11) >= 0.11.1
BuildRequires:  crate(windows-link-0.2) >= 0.2.1
BuildRequires:  crate(windows-sys-0.61) >= 0.61.2
BuildRequires:  crate(zmij-1) >= 1.0.23

Requires:       pam
Requires:       systemd
%{?systemd_requires}

%description
greetd is a minimal and flexible login manager daemon. It makes no
assumptions about the greeter: any program that speaks the greetd IPC
protocol, such as gtkgreet, can be used as the login interface. This package
also ships agreety, a simple text-mode greeter.

%prep -a
rm -f Cargo.lock

%install
install -Dpm0755 target/release/greetd %{buildroot}%{_bindir}/greetd
install -Dpm0755 target/release/agreety %{buildroot}%{_bindir}/agreety
install -Dpm0644 greetd.service %{buildroot}%{_unitdir}/greetd.service
install -Dpm0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/greetd.conf
install -Dpm0644 %{SOURCE2} %{buildroot}%{_sysconfdir}/pam.d/greetd
install -Dpm0644 %{SOURCE3} %{buildroot}%{_sysconfdir}/pam.d/greetd-greeter
install -Dpm0644 %{SOURCE4} %{buildroot}%{_sysconfdir}/greetd/config.toml
install -d %{buildroot}%{_localstatedir}/lib/greetd
install -d %{buildroot}%{_mandir}/man1 %{buildroot}%{_mandir}/man5 %{buildroot}%{_mandir}/man7
scdoc < man/agreety-1.scd > %{buildroot}%{_mandir}/man1/agreety.1
scdoc < man/greetd-1.scd > %{buildroot}%{_mandir}/man1/greetd.1
scdoc < man/greetd-5.scd > %{buildroot}%{_mandir}/man5/greetd.5
scdoc < man/greetd-ipc-7.scd > %{buildroot}%{_mandir}/man7/greetd-ipc.7

%check
cargo test --offline -p greetd -p agreety

%pre
%sysusers_create_package %{name} %{SOURCE1}

%post
%systemd_post greetd.service

%preun
%systemd_preun greetd.service

%postun
%systemd_postun greetd.service

%files
%doc README.md
%license LICENSE
%{_bindir}/greetd
%{_bindir}/agreety
%{_unitdir}/greetd.service
%{_sysusersdir}/greetd.conf
%dir %{_sysconfdir}/greetd
%config(noreplace) %{_sysconfdir}/greetd/config.toml
%config(noreplace) %{_sysconfdir}/pam.d/greetd
%config(noreplace) %{_sysconfdir}/pam.d/greetd-greeter
%attr(0750, greeter, greeter) %dir %{_localstatedir}/lib/greetd
%{_mandir}/man1/agreety.1*
%{_mandir}/man1/greetd.1*
%{_mandir}/man5/greetd.5*
%{_mandir}/man7/greetd-ipc.7*

%changelog
%autochangelog
