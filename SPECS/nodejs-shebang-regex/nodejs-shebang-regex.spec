# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-shebang-regex
Version:        3.0.0
Release:        %autorelease
Summary:        Regular expression for matching a shebang line
License:        MIT
URL:            sindresorhus/shebang-regex
VCS:            git:sindresorhus/shebang-regex.git
#!RemoteAsset:  sha256:21249eb58351aeefd71deda1e8368f78b6a201ef2aec66b1b83737f82828e04f
Source0:        https://registry.npmjs.org/shebang-regex/-/shebang-regex-3.0.0.tgz
Provides:       npm(shebang-regex) = 3.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Regular expression for matching a shebang line

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/shebang-regex/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/shebang-regex/package.json

%files
%{_prefix}/lib/node_modules/shebang-regex

%changelog
%autochangelog
