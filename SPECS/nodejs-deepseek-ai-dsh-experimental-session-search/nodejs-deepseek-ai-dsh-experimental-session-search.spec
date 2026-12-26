# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-session-search
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Give agents tools to search and read earlier sessions from the current workspace.
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ec62014a70293d180fdfd39be228dc573ba48d2d117b314d610a0c1721148e9e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-session-search/-/dsh-experimental-session-search-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-session-search) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-session-query-sqlite) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-session-query) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session-query-sqlite) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-session-query) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Give agents tools to search and read earlier sessions from the current workspace.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-session-search/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-session-search/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-session-search

%changelog
%autochangelog
