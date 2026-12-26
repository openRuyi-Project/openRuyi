# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-client-ui-forge
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Session panel entries for a Session's change requests, with a worktree option for new Sessions and its Host Remote
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:80a7147eab3bf0a23f49d5725e1c8dc346856253049c9dee754749e8402d13e5
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-client-ui-forge/-/dsh-experimental-client-ui-forge-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-client-ui-forge) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(diff) = 9.0.0
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
BuildRequires:  npm(picomatch) = 4.0.7
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-experimental-worktree) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-experimental-forge) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(diff) = 9.0.0
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-storage-domain) = 0.3.0-rc.5
Requires:       npm(picomatch) = 4.0.7
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-experimental-worktree) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-experimental-forge) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5

%description
Session panel entries for a Session's change requests, with a worktree option for new Sessions and its Host Remote

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-forge/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-forge/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-forge

%changelog
%autochangelog
