# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-query
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Combined session query service contract with concrete reads, traces, and filters
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:74a1dc610df7e90daaa27b100e842fa320e2fcc2be8ffe35c7fb98f0d643a61d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-query/-/dsh-session-query-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-query) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-session-format-catalog) = 0.3.0-rc.5
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-data) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session-format-catalog) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-data) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-title) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tool-todo) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-projection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Combined session query service contract with concrete reads, traces, and filters

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-query/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-query/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-query

%changelog
%autochangelog
