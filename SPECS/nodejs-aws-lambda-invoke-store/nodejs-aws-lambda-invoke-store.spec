# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-lambda-invoke-store
Version:        0.3.0
Release:        %autorelease
Summary:        Invoke scoped data storage for AWS Lambda Node.js Runtime Environment
License:        Apache-2.0
URL:            https://github.com/awslabs/aws-lambda-invoke-store
VCS:            git:https://github.com/awslabs/aws-lambda-invoke-store.git
#!RemoteAsset:  sha256:3966c63d66e7452c75c0cccb46fcf20f9a23211a8123cdcaa89a6c2942f3097c
Source0:        https://registry.npmjs.org/@aws/lambda-invoke-store/-/lambda-invoke-store-0.3.0.tgz
Provides:       npm(@aws/lambda-invoke-store) = 0.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Invoke scoped data storage for AWS Lambda Node.js Runtime Environment

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws/lambda-invoke-store/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws/lambda-invoke-store/package.json

%files
%{_prefix}/lib/node_modules/@aws/lambda-invoke-store

%changelog
%autochangelog
