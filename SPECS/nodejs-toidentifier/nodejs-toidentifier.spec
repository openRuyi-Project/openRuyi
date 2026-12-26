# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-toidentifier
Version:        1.0.1
Release:        %autorelease
Summary:        Convert a string of words to a JavaScript identifier
License:        MIT
URL:            component/toidentifier
VCS:            git:component/toidentifier.git
#!RemoteAsset:  sha256:a457daeeeeb4b9eb9c3b0f01f5e002ebe0ccd14ae1042b0e2b3ef6d5da7030a2
Source0:        https://registry.npmjs.org/toidentifier/-/toidentifier-1.0.1.tgz
Provides:       npm(toidentifier) = 1.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Convert a string of words to a JavaScript identifier

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/toidentifier/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/toidentifier/package.json

%files
%{_prefix}/lib/node_modules/toidentifier

%changelog
%autochangelog
