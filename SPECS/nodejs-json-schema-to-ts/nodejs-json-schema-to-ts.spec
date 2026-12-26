# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-json-schema-to-ts
Version:        3.1.1
Release:        %autorelease
Summary:        Infer typescript types from your JSON schemas!
License:        MIT
URL:            https://github.com/ThomasAribart/json-schema-to-ts
VCS:            git:https://github.com/ThomasAribart/json-schema-to-ts.git
#!RemoteAsset:  sha256:bd2e8ecc872d73aef5bdee9ff00370a797436960b9728c525179f7c837efccbe
Source0:        https://registry.npmjs.org/json-schema-to-ts/-/json-schema-to-ts-3.1.1.tgz
Provides:       npm(json-schema-to-ts) = 3.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@babel/runtime) = 7.29.20
BuildRequires:  npm(ts-algebra) = 2.0.0
Requires:       npm(@babel/runtime) = 7.29.20
Requires:       npm(ts-algebra) = 2.0.0

%description
Infer typescript types from your JSON schemas!

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/json-schema-to-ts/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/json-schema-to-ts/package.json

%files
%{_prefix}/lib/node_modules/json-schema-to-ts

%changelog
%autochangelog
