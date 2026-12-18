# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           relic
%define go_import_path  github.com/sassoftware/relic/v8

Name:           go-github-sassoftware-relic-v8
Version:        8.2.0
Release:        %autorelease
Summary:        Artifact signing and verification libraries from SAS Relic
License:        Apache-2.0
URL:            https://github.com/sassoftware/relic
#!RemoteAsset:  sha256:d4d78c5c136aa67f9bde611f1268cef118c4c42955a12818194c3e2fef504b42
Source0:        https://github.com/sassoftware/relic/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go)
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/beevik/etree)
BuildRequires:  go(github.com/blakesmith/ar)
BuildRequires:  go(github.com/bradfitz/gomemcache/memcache)
BuildRequires:  go(github.com/cli/browser)
BuildRequires:  go(github.com/go-asn1-ber/asn1-ber)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gregjones/httpcache)
BuildRequires:  go(github.com/howeyc/gopass)
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/lib/pq)
BuildRequires:  go(github.com/miekg/pkcs11)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/peterbourgon/diskv)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/rs/zerolog)
BuildRequires:  go(github.com/sassoftware/go-rpmutils)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/streadway/amqp)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/xi2/xz)
BuildRequires:  go(github.com/zalando/go-keyring)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(howett.net/plist)
BuildRequires:  go(software.sslmate.com/src/go-pkcs12)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go)
Requires:       go(github.com/Azure/azure-sdk-for-go)
Requires:       go(github.com/AzureAD/microsoft-authentication-library-for-go)
Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/beevik/etree)
Requires:       go(github.com/blakesmith/ar)
Requires:       go(github.com/bradfitz/gomemcache/memcache)
Requires:       go(github.com/cli/browser)
Requires:       go(github.com/go-asn1-ber/asn1-ber)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/golang/snappy)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gregjones/httpcache)
Requires:       go(github.com/howeyc/gopass)
Requires:       go(github.com/kr/pretty)
Requires:       go(github.com/lib/pq)
Requires:       go(github.com/miekg/pkcs11)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/peterbourgon/diskv)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/rs/zerolog)
Requires:       go(github.com/sassoftware/go-rpmutils)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/streadway/amqp)
Requires:       go(github.com/xi2/xz)
Requires:       go(github.com/zalando/go-keyring)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/api)
Requires:       go(google.golang.org/genproto)
Requires:       go(howett.net/plist)
Requires:       go(software.sslmate.com/src/go-pkcs12)

%description
github.com/sassoftware/relic/v8 provides Go libraries for signing and verifying
Authenticode, Debian, RPM, Java JAR, XMLDSig, PKCS#7, PKCS#9, and PGP artifacts.

%prep -a
# Remove Azure/GCP token providers requiring cloud SDK submodules absent in openRuyi;
# keep functest fixtures for %check and strip them in %install -a.
rm -rf distro doc scripts token/azuretoken token/gcloudtoken
sed -i '/azuretoken\|gcloudtoken/d' token/open/open.go

%install -a
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/functest

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
