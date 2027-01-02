# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           amazon-ecr-credential-helper
%define go_import_path  github.com/awslabs/amazon-ecr-credential-helper/ecr-login

Name:           amazon-ecr-credential-helper
Version:        0.12.0
Release:        %autorelease
Summary:        Docker credential helper for Amazon Elastic Container Registry
License:        Apache-2.0
URL:            https://github.com/awslabs/amazon-ecr-credential-helper
#!RemoteAsset:  sha256:c874cc88850330fd7a93452c7c654737fa37f06916153cf818e49088197a5e4c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/ecr)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/ecrpublic)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/docker/docker-credential-helpers)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sys)

%description
Amazon ECR Credential Helper automatically fetches temporary ECR credentials
for Docker using the AWS SDK for Go.

%package     -n go-github-awslabs-amazon-ecr-credential-helper-ecr-login
Summary:        Go library for %{name}
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/ecr)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/ecrpublic)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/docker/docker-credential-helpers)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(golang.org/x/sys)

%description -n go-github-awslabs-amazon-ecr-credential-helper-ecr-login
This package provides the reusable Go library source for
github.com/awslabs/amazon-ecr-credential-helper/ecr-login.

%prep -a
rm -rf ecr-login/vendor

%build
%{go_common}
rm -rf %{_builddir}/go/src/%{go_import_path}
install -d %{_builddir}/go/src/%{go_import_path}
cp -a ecr-login/. %{_builddir}/go/src/%{go_import_path}/
cd %{_builddir}/go/src/%{go_import_path}
%{__go} build -o %{_builddir}/docker-credential-ecr-login ./cli/docker-credential-ecr-login

%install
install -D -m 0755 %{_builddir}/docker-credential-ecr-login \
    %{buildroot}%{_bindir}/docker-credential-ecr-login
install -D -m 0644 docs/docker-credential-ecr-login.1 \
    %{buildroot}%{_mandir}/man1/docker-credential-ecr-login.1
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
cp -a ecr-login/. %{buildroot}%{go_sys_gopath}/%{go_import_path}/

%check
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%{__go} test -v -vet=off ./...

%files
%doc CHANGELOG.md NOTICE README.md
%license LICENSE THIRD-PARTY-LICENSES
%{_bindir}/docker-credential-ecr-login
%{_mandir}/man1/docker-credential-ecr-login.1*

%files -n go-github-awslabs-amazon-ecr-credential-helper-ecr-login
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
