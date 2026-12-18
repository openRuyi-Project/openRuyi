# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mkcert
%define go_import_path  filippo.io/mkcert

Name:           mkcert
Version:        1.4.4
Release:        %autorelease
Summary:        Create locally trusted development certificates
License:        BSD-3-Clause
URL:            https://github.com/FiloSottile/mkcert
#!RemoteAsset:  sha256:32bd5519581bf0b03f53e5b22721692b99f39ab5b161dc27532c51eafa512ca9
Source0:        https://github.com/FiloSottile/mkcert/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  openssl
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(howett.net/plist)
BuildRequires:  go(software.sslmate.com/src/go-pkcs12)

# System and NSS trust management, privileged writes, and JAVA_HOME support.
Requires:       ca-certificates
Requires:       coreutils
Requires:       nss
Requires:       sudo
Requires:       /usr/bin/keytool

%description
mkcert creates a local certificate authority and development certificates
for DNS names, IP addresses, and email addresses. It can manage the local
CA in system, browser, and Java trust stores.

%package     -n go-filippo-mkcert
Summary:        Go source for mkcert
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(golang.org/x/net)
Requires:       go(howett.net/plist)
Requires:       go(software.sslmate.com/src/go-pkcs12)

%description -n go-filippo-mkcert
This package contains the complete Go source for mkcert.

%build
%{go_common}
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
%__go build %{go_build_flags_default} -ldflags '-X main.Version=%{version}' -o %{_builddir}/mkcert .

%install
install -D -m 0755 %{_builddir}/mkcert %{buildroot}%{_bindir}/mkcert
%buildsystem_golangmodules_install

%check -a
# Generate certificates in a private directory without installing a trusted CA.
export CAROOT=%{_builddir}/mkcert-smoke/ca
mkdir -p %{_builddir}/mkcert-smoke
cd %{_builddir}/mkcert-smoke
test "$(%{buildroot}%{_bindir}/mkcert -version)" = %{version}
%{buildroot}%{_bindir}/mkcert -cert-file rsa.pem -key-file rsa-key.pem localhost 127.0.0.1 ::1
openssl verify -CAfile "$CAROOT/rootCA.pem" rsa.pem
openssl x509 -in rsa.pem -noout -checkhost localhost
openssl x509 -in rsa.pem -noout -checkip 127.0.0.1
openssl pkey -in rsa-key.pem -check -noout
%{buildroot}%{_bindir}/mkcert -ecdsa -cert-file ecdsa.pem -key-file ecdsa-key.pem localhost
openssl verify -CAfile "$CAROOT/rootCA.pem" ecdsa.pem
openssl pkey -in ecdsa-key.pem -check -noout

%files
%doc README.md AUTHORS
%license LICENSE
%{_bindir}/mkcert

%files -n go-filippo-mkcert
%doc README.md AUTHORS
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
