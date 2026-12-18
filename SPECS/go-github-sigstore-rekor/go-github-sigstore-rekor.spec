# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rekor
%define go_import_path  github.com/sigstore/rekor

Name:           go-github-sigstore-rekor
Version:        1.5.5
Release:        %autorelease
Summary:        Sigstore Rekor transparency log client, types, and verification Go library
License:        Apache-2.0
URL:            https://github.com/sigstore/rekor
#!RemoteAsset:  sha256:b42e4157f24664746cf9dbbca00f2dcf7260383218e15d5723c8174ae3280c42
Source0:        https://github.com/sigstore/rekor/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(cloud.google.com/go)
BuildRequires:  go(cloud.google.com/go/iam)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/asaskevich/govalidator)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/go-openapi/errors)
BuildRequires:  go(github.com/go-openapi/runtime)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/go-openapi/swag)
BuildRequires:  go(github.com/go-openapi/validate)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/rpmpack)
BuildRequires:  go(github.com/in-toto/in-toto-golang)
BuildRequires:  go(github.com/jedisct1/go-minisign)
BuildRequires:  go(github.com/sassoftware/go-rpmutils)
BuildRequires:  go(github.com/sassoftware/relic/v8)
BuildRequires:  go(github.com/secure-systems-lab/go-securesystemslib)
BuildRequires:  go(github.com/sigstore/protobuf-specs)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/theupdateframework/go-tuf)
BuildRequires:  go(github.com/transparency-dev/merkle)
BuildRequires:  go(github.com/veraison/go-cose)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/mod)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/ini.v1)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(cloud.google.com/go)
Requires:       go(cloud.google.com/go/iam)
Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/asaskevich/govalidator)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/go-openapi/errors)
Requires:       go(github.com/go-openapi/runtime)
Requires:       go(github.com/go-openapi/strfmt)
Requires:       go(github.com/go-openapi/swag)
Requires:       go(github.com/go-openapi/validate)
Requires:       go(github.com/go-viper/mapstructure/v2)
Requires:       go(github.com/in-toto/in-toto-golang)
Requires:       go(github.com/jedisct1/go-minisign)
Requires:       go(github.com/sassoftware/go-rpmutils)
Requires:       go(github.com/sassoftware/relic/v8)
Requires:       go(github.com/secure-systems-lab/go-securesystemslib)
Requires:       go(github.com/sigstore/protobuf-specs)
Requires:       go(github.com/sigstore/sigstore)
Requires:       go(github.com/theupdateframework/go-tuf)
Requires:       go(github.com/transparency-dev/merkle)
Requires:       go(github.com/veraison/go-cose)
Requires:       go(go.uber.org/zap)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/mod)
Requires:       go(google.golang.org/api)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/ini.v1)
Requires:       go(sigs.k8s.io/yaml)

%description
github.com/sigstore/rekor provides the generated client, PKI, entry types,
TLE, and verification Go packages for Sigstore Rekor v1.

%prep -a
# Remove Trillian/Redis/PubSub server backends and fuzz harnesses; keep client, PKI, and all entry types.
rm -rf cmd config hack internal/trillianclient pkg/api pkg/fuzz pkg/generated/restapi \
       pkg/indexstorage pkg/pubsub pkg/sharding pkg/signer pkg/storage pkg/tle/tle_fuzz_test.go \
       pkg/trillianclient pkg/types/intoto/e2e_test.go release scripts tests
find . -name '*fuzz_test.go' -delete
# Adapt go-swagger v0.33 ContextualTransport calls to openRuyi's go-openapi/runtime 0.29.4 ClientTransport.
sed -i \
    -e 's/runtime\.ContextualTransport/runtime.ClientTransport/g' \
    -e 's/result, err := a\.transport\.SubmitContext(ctx, op)/op.Context = ctx; result, err := a.transport.Submit(op)/g' \
    pkg/generated/client/*/*_client.go pkg/generated/client/rekor_client.go pkg/verify/verify_test.go

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
