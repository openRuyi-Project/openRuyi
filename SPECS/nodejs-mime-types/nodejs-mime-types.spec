# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-mime-types
Version:        3.0.2
Release:        %autorelease
Summary:        The ultimate javascript content-type utility.
License:        MIT
URL:            jshttp/mime-types
VCS:            git:jshttp/mime-types.git
#!RemoteAsset:  sha256:59e6b71694a6669f70bae2da3bf43bc91720748bb9ecbbe956455940f0d34973
Source0:        https://registry.npmjs.org/mime-types/-/mime-types-3.0.2.tgz
Provides:       npm(mime-types) = 3.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(mime-db) = 1.54.0
Requires:       npm(mime-db) = 1.54.0

%description
The ultimate javascript content-type utility.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/mime-types/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/mime-types/package.json

%files
%{_prefix}/lib/node_modules/mime-types

%changelog
%autochangelog
