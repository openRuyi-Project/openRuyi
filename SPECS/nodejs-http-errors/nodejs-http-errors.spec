# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-http-errors
Version:        2.0.1
Release:        %autorelease
Summary:        Create HTTP error objects
License:        MIT
URL:            jshttp/http-errors
VCS:            git:jshttp/http-errors.git
#!RemoteAsset:  sha256:5f56d2d89ee168952a71ea5eb1218b0a5664e21fc0667ad3b4ebb124b69c7bc3
Source0:        https://registry.npmjs.org/http-errors/-/http-errors-2.0.1.tgz
Provides:       npm(http-errors) = 2.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(depd) = 2.0.0
BuildRequires:  npm(inherits) = 2.0.4
BuildRequires:  npm(setprototypeof) = 1.2.0
BuildRequires:  npm(statuses) = 2.0.2
BuildRequires:  npm(toidentifier) = 1.0.1
Requires:       npm(depd) = 2.0.0
Requires:       npm(inherits) = 2.0.4
Requires:       npm(setprototypeof) = 1.2.0
Requires:       npm(statuses) = 2.0.2
Requires:       npm(toidentifier) = 1.0.1

%description
Create HTTP error objects

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/http-errors/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/http-errors/package.json

%files
%{_prefix}/lib/node_modules/http-errors

%changelog
%autochangelog
